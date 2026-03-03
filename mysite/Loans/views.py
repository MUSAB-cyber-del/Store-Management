from django.utils import timezone
from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect, render
from Management.models import Order
from .models import Loan , Payment


def create_loan(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == "POST":
        
        duration = request.POST.get("duration_months") or 1  
        interest_rate = request.POST.get("interest_rate") or 5.0  

        
        try:
            duration = int(duration)
            interest_rate = float(interest_rate)
        except ValueError:
            duration = 1
            interest_rate = 5.0

        
        loan=Loan.objects.create(
            order=order,
            loan_amount=order.total_price(),
            duration_months=duration,
            interest_rate=interest_rate,
            loan_date=timezone.now(),
            status="pending"
        )

        return render(request, "Loans/loan_receipt.html", {"loan": loan})  

    return render(request, "Loans/create_loan.html", {"order": order})

def loan_list(request):
    loans = Loan.objects.all()
    return render(request, "Loans/loan_list.html", {"loans": loans})

def loan_detail(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id)
    payments = loan.payment_set.all()

    return render(request, "Loans/loan_detail.html", {
        "loan": loan,
        "payments": payments
    })


def loan_payments(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id)
    payments = loan.payment_set.all()

    return render(request, "Loans/loan_payments.html", {
        "loan": loan,
        "payments": payments
    })

