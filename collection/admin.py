from django.contrib import admin
from django.db.models import Sum
from .models import Member, Payment, Receipt, Expense


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ("name", "flat_number", "mobile", "amount_due", "payment_status")
    search_fields = ("name", "flat_number", "mobile")


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        "payer_name",
        "flat_number",
        "amount",
        "transaction_id",
        "payment_date",
        "status",
        "receipt_status",
    )
    search_fields = ("payer_name", "flat_number", "transaction_id")
    list_filter = ("status", "payment_method", "payment_date")

    fields = (
        "member",
        "payer_name",
        "flat_number",
        "amount",
        "payment_method",
        "transaction_id",
        "payment_date",
        "status",
    )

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

        super().save_model(request, obj, form, change)

        if obj.status == "PAID":
            Receipt.objects.get_or_create(
                payment=obj,
                defaults={
                    "receipt_number": f"SCR-{obj.payment_date.year}-{obj.id:04d}"
                },
            )
        else:
            Receipt.objects.filter(payment=obj).delete()

        member_ids = {obj.member_id, old_member_id} - {None}

        for member in Member.objects.filter(id__in=member_ids):
            paid_amount = (
                Payment.objects.filter(member=member, status="PAID")
                .aggregate(total=Sum("amount"))["total"]
                or 0
            )

            if paid_amount >= member.amount_due:
                member.payment_status = "PAID"
            elif paid_amount > 0:
                member.payment_status = "PARTIAL"
            else:
                member.payment_status = "PENDING"

            member.save(update_fields=["payment_status"])


@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):
    list_display = ("receipt_number", "payment", "generated_date")
    search_fields = (
        "receipt_number",
        "payment__payer_name",
        "payment__transaction_id",
    )


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ("expense_name", "amount", "expense_date", "description")
    search_fields = ("expense_name", "description")
    list_filter = ("expense_date",)
