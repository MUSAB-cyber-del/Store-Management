from django.utils import timezone
from django.db import models

from Management.models import Order

# Create your models here.
from django.db import models

class Loan(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    loan_amount = models.FloatField()
    loan_date = models.DateTimeField(default=timezone.now)
    status = models.CharField(
        max_length=20,
        choices=[('pending','Pending'),('approved','Approved'),('rejected','Rejected')],
        default='pending'
    )
    duration_months = models.IntegerField(default=1)
    interest_rate = models.FloatField(default=5.0)

    @property
    def interest_amount(self):
        return round((self.loan_amount * self.interest_rate) / 100, 2)

    @property
    def total_payable(self):
        return round(self.loan_amount + self.interest_amount, 2)

    @property
    def total_paid(self):
        total = sum(payment.amount_paid for payment in self.payment_set.all())
        return round(total, 2)

    @property
    def remaining_amount(self):
        remaining = self.total_payable - self.total_paid
        return round(max(remaining, 0), 2)

    @property
    def profit_earned(self):
        if self.total_paid <= self.loan_amount:
            return 0
        return round(self.total_paid - self.loan_amount, 2)

    @property
    def is_completed(self):
        return self.total_paid >= self.total_payable
        
class Payment(models.Model):
    loan = models.ForeignKey(Loan, on_delete=models.CASCADE)
    amount_paid = models.FloatField()
    payment_date = models.DateTimeField(default=timezone.now)    