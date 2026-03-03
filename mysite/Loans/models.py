from django.utils import timezone
from django.db import models

from Management.models import Order

# Create your models here.
class Loan(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    loan_amount = models.FloatField()
    loan_date = models.DateTimeField(default=timezone.now)

    status = models.CharField(
    max_length=20,
    choices=[
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ],
    default='pending'
)
    duration_months = models.IntegerField(default=1)
    interest_rate = models.FloatField(default=5.0)

    def __str__(self):
        return f"Loan for Order #{self.order.id}"
    
    def total_payable(self):
        return self.loan_amount + (self.loan_amount * self.interest_rate / 100)
    
class Payment(models.Model):
    loan = models.ForeignKey(Loan, on_delete=models.CASCADE)
    amount_paid = models.FloatField()
    payment_date = models.DateTimeField(default=timezone.now)    