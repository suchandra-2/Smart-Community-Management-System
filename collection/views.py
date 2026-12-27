
from decimal import Decimal, InvalidOperation
from datetime import date

from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum

from .models import Member, Payment, Receipt, Expense
from ai.collection_prediction import predict_next_month


# ============================================================
# HELPER: CALCULATE A MEMBER'S VERIFIED PAYMENTS
# ============================================================

def get_member_paid_amount(member):
    result = Payment.objects.filter(
        member=member,
        status="PAID"
    ).aggregate(total=Sum("amount"))

    return result["total"] or Decimal("0.00")


# ============================================================
# HELPER: PREPARE MEMBER PAYMENT STATUSES FOR DISPLAY
# ============================================================

def prepare_member_statuses(members):
    paid_members = 0
    pending_members = 0
    partial_members = 0
    expected_collection = Decimal("0.00")
    pending_amount = Decimal("0.00")

    for member in members:
        expected_collection += member.amount_due

        paid_amount = get_member_paid_amount(member)

        remaining = max(
            member.amount_due - paid_amount,
            Decimal("0.00")
        )

        pending_amount += remaining

        if paid_amount >= member.amount_due:
            member.payment_status = "PAID"
            paid_members += 1

        elif paid_amount > 0:
            member.payment_status = "PARTIAL"
            partial_members += 1
            pending_members += 1

        else:
            member.payment_status = "PENDING"
            pending_members += 1

    return {
        "paid_members": paid_members,
        "pending_members": pending_members,
        "partial_members": partial_members,
        "expected_collection": expected_collection,
        "pending_amount": pending_amount,
    }


# ============================================================
# HOME DASHBOARD
# ============================================================

def home(request):
    members = list(Member.objects.all().order_by("id"))

    summary = prepare_member_statuses(members)

    collected_amount = (
        Payment.objects.filter(status="PAID")
        .aggregate(total=Sum("amount"))["total"]
        or Decimal("0.00")
    )

    total_expenses = (
        Expense.objects.aggregate(total=Sum("amount"))["total"]
        or Decimal("0.00")
    )

    remaining_balance = collected_amount - total_expenses

    prediction = predict_next_month()

    return render(
        request,
        "collection/home.html",
        {
            "members": members,
            "total_members": len(members),
            "paid_members": summary["paid_members"],
            "pending_members": summary["pending_members"],
            "partial_members": summary["partial_members"],
            "expected_collection": summary["expected_collection"],
            "collected_amount": collected_amount,
            "pending_amount": summary["pending_amount"],
            "total_expenses": total_expenses,
            "remaining_balance": remaining_balance,
            "prediction": prediction,
        }
    )


# ============================================================
# PAYMENT PORTAL
# ============================================================

def payment_page(request):
    payments = Payment.objects.all().order_by("-id")

    return render(
        request,
        "collection/payment.html",
        {
            "payments": payments,
        }
    )


# ============================================================
# SUBMIT PAYMENT
# ============================================================

def submit_payment(request):
    if request.method != "POST":
        return render(
            request,
            "collection/payment_submit.html"
        )

    payer_name = request.POST.get(
        "payer_name", ""
    ).strip()

    flat_number = request.POST.get(
        "flat_number", ""
    ).strip()

    amount_text = request.POST.get(
        "amount", ""
    ).strip()

    transaction_id = request.POST.get(
        "transaction_id", ""
    ).strip()

    payment_date_text = request.POST.get(
        "payment_date", ""
    ).strip()

    form_data = {
        "payer_name": payer_name,
        "flat_number": flat_number,
        "amount": amount_text,
        "transaction_id": transaction_id,
        "payment_date": payment_date_text,
    }

    def show_error(message):
        return render(
            request,
            "collection/payment_submit.html",
            {
                "error": message,
                **form_data,
            }
        )

    if not payer_name:
        return show_error("Please enter your name.")

    try:
        amount_value = Decimal(amount_text)

    except (InvalidOperation, ValueError):
        return show_error(
            "Please enter a valid payment amount."
        )

    if not amount_value.is_finite() or amount_value <= 0:
        return show_error(
            "Please enter a payment amount greater than ₹0."
        )

    if amount_value.as_tuple().exponent < -2:
        return show_error(
            "Please enter an amount with no more than 2 decimal places."
        )

    if amount_value >= Decimal("100000000"):
        return show_error(
            "Please enter a smaller valid amount."
        )

    if not transaction_id:
        return show_error(
            "Please enter the UTR / Transaction ID."
        )

    if Payment.objects.filter(
        transaction_id=transaction_id
    ).exists():
        return show_error(
            "This UTR / Transaction ID already exists. "
            "Please check it and enter a unique transaction ID."
        )

    try:
        payment_date = date.fromisoformat(payment_date_text)

    except (ValueError, TypeError):
        return show_error(
            "Please select a valid payment date."
        )

    member = None

    if flat_number:
        member = Member.objects.filter(
            name__iexact=payer_name,
            flat_number__iexact=flat_number
        ).first()

    else:
        matching_members = Member.objects.filter(
            name__iexact=payer_name
        )

        if matching_members.count() == 1:
            member = matching_members.first()

    payment = Payment.objects.create(
        member=member,
        payer_name=payer_name,
        flat_number=flat_number,
        amount=amount_value,
        payment_method="UPI",
        transaction_id=transaction_id,
        payment_date=payment_date,
        status="PENDING",
    )

    return render(
        request,
        "collection/payment_success.html",
        {
            "payment": payment,
            "payer_name": payer_name,
            "flat_number": flat_number,
            "transaction_id": transaction_id,
            "amount": amount_value,
        }
    )


# ============================================================
# RECEIPT PAGE — LOGIN REQUIRED
# ============================================================

@login_required(login_url="/admin/login/")
def receipt_page(request, receipt_id):
    receipt = get_object_or_404(
        Receipt.objects.select_related("payment"),
        id=receipt_id,
        payment__status="PAID",
    )

    return render(
        request,
        "collection/receipt.html",
        {
            "receipt": receipt,
        }
    )


# ============================================================
# COMMITTEE DASHBOARD — STAFF LOGIN REQUIRED
# ============================================================

@staff_member_required(login_url="/admin/login/")
def committee_dashboard(request):
    members = list(Member.objects.all().order_by("id"))

    payments = Payment.objects.select_related(
        "member"
    ).order_by("-id")

    expenses = Expense.objects.all().order_by("-id")

    summary = prepare_member_statuses(members)

    collected_amount = (
        Payment.objects.filter(status="PAID")
        .aggregate(total=Sum("amount"))["total"]
        or Decimal("0.00")
    )

    total_expenses = (
        Expense.objects.aggregate(total=Sum("amount"))["total"]
        or Decimal("0.00")
    )

    remaining_balance = collected_amount - total_expenses

    prediction = predict_next_month()

    return render(
        request,
        "collection/committee_dashboard.html",
        {
            "members": members,
            "payments": payments,
            "expenses": expenses,
            "total_members": len(members),
            "paid_members": summary["paid_members"],
            "pending_members": summary["pending_members"],
            "partial_members": summary["partial_members"],
            "expected_collection": summary["expected_collection"],
            "collected_amount": collected_amount,
            "pending_amount": summary["pending_amount"],
            "total_expenses": total_expenses,
            "remaining_balance": remaining_balance,
            "prediction": prediction,
        }
    )
