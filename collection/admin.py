
from django.contrib import admin
from django import forms
from django.db.models import Sum

from .models import Member, Payment, Receipt, Expense


# ============================================================
# PAYMENT ADMIN FORM
# ============================================================

class PaymentAdminForm(forms.ModelForm):

    status = forms.ChoiceField(
        choices=[
            ("PENDING", "Pending"),
            ("PAID", "Paid"),
            ("REJECTED", "Rejected"),
        ],
        initial="PENDING",
    )

    class Meta:
        model = Payment
        fields = "__all__"


# ============================================================
# MEMBER ADMIN
# ============================================================

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "flat_number",
        "mobile",
        "amount_due",
        "payment_status",
    )

    search_fields = ("name", "flat_number", "mobile")


# ============================================================
# PAYMENT ADMIN
# ============================================================

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    form = PaymentAdminForm

    list_display = (
        "payer_name",
        "flat_number",
        "amount",
        "transaction_id",
        "payment_date",
        "status",
        "receipt_status",
    )

    search_fields = (
        "payer_name",
        "flat_number",
        "transaction_id",
    )

    list_filter = (
        "status",
        "payment_method",
        "payment_date",
    )

    def get_fields(self, request, obj=None):

        payment_fields = (
            "member",
            "payer_name",
            "flat_number",
            "amount",
            "payment_method",
            "transaction_id",
            "payment_date",
        )

        if obj is None:
            return payment_fields

        return payment_fields + ("status",)

    def get_readonly_fields(self, request, obj=None):

        if obj is not None:
            return (
                "member",
                "payer_name",
                "flat_number",
                "amount",
                "payment_method",
                "transaction_id",
                "payment_date",
            )

        return ()

    @admin.display(description="Receipt")
    def receipt_status(self, obj):

        try:
            return f"Generated: {obj.receipt.receipt_number}"

        except Receipt.DoesNotExist:
            return "Not generated"

    def save_model(self, request, obj, form, change):

        old_member_id = None

        if change:
            old_member_id = (
                Payment.objects.filter(pk=obj.pk)
                .values_list("member_id", flat=True)
                .first()
            )

        else:
            # New payments must always start as pending.
            obj.status = "PENDING"

        super().save_model(request, obj, form, change)

        # Generate receipt only after committee approval.
        if obj.status == "PAID":

            Receipt.objects.get_or_create(
                payment=obj,
                defaults={
                    "receipt_number": (
                        f"SCR-{obj.payment_date.year}-{obj.id:04d}"
                    )
                },
            )

        else:

            Receipt.objects.filter(payment=obj).delete()

        # Update the member's payment status.
        member_ids = {obj.member_id, old_member_id} - {None}

        for member in Member.objects.filter(id__in=member_ids):

            paid_amount = (
                Payment.objects.filter(
                    member=member,
                    status="PAID",
                ).aggregate(total=Sum("amount"))["total"] or 0
            )

            if paid_amount >= member.amount_due:

                member.payment_status = "PAID"

            elif paid_amount > 0:

                member.payment_status = "PARTIAL"

            else:

                member.payment_status = "PENDING"

            member.save(update_fields=["payment_status"])


# ============================================================
# RECEIPT ADMIN
# ============================================================

@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):

    list_display = (
        "receipt_number",
        "payment",
        "generated_date",
    )

    search_fields = (
        "receipt_number",
        "payment__payer_name",
        "payment__transaction_id",
    )

    readonly_fields = (
        "payment",
        "receipt_number",
        "generated_date",
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


# ============================================================
# EXPENSE ADMIN
# ============================================================

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):

    list_display = (
        "expense_name",
        "amount",
        "expense_date",
        "description",
    )

    search_fields = (
        "expense_name",
        "description",
    )

    list_filter = ("expense_date",)
