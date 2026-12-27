
from django.db import models
from django.db.models import Q


class Member(models.Model):
    name = models.CharField(max_length=100)
    flat_number = models.CharField(max_length=20)
    mobile = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    amount_due = models.DecimalField(max_digits=10, decimal_places=2)
    payment_status = models.CharField(max_length=20, default="PENDING")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(amount_due__gt=0),
                name="member_amount_due_positive",
            )
        ]

    def __str__(self):
        return f"{self.name} - Flat {self.flat_number}"


class Payment(models.Model):
    member = models.ForeignKey(
        Member,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    payer_name = models.CharField(max_length=100)
    flat_number = models.CharField(max_length=20, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, default="UPI")
    transaction_id = models.CharField(max_length=100, unique=True)
    payment_date = models.DateField()
    status = models.CharField(max_length=20, default="PENDING")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(amount__gt=0),
                name="payment_amount_positive",
            )
        ]

    def __str__(self):
        return f"{self.payer_name} - ₹{self.amount} - {self.status}"


class Receipt(models.Model):
    payment = models.OneToOneField(Payment, on_delete=models.CASCADE)
    receipt_number = models.CharField(max_length=50, unique=True)
    generated_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.receipt_number


class Expense(models.Model):
    expense_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    expense_date = models.DateField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(amount__gt=0),
                name="expense_amount_positive",
            )
        ]

    def __str__(self):
        return f"{self.expense_name} - ₹{self.amount}"
