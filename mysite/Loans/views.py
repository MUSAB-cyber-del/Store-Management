from django.utils import timezone
from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect, render
from Management.models import Order
from .models import Loan , Payment
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Sum, F, FloatField

def request_loan(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == "POST":
        # Create loan with default values; user cannot set them
        loan = Loan.objects.create(
            order=order,
            loan_amount=order.total_price(),
            duration_months=1,          # default 1 month
            interest_rate=5.0,          # default 5%
            status="pending",
            loan_date=timezone.now()
        )
        return redirect('loan_receipt', loan_id=loan.id)

    return render(request, "Loans/request_loan.html", {"order": order})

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

def is_owner(user):
    return user.groups.filter(name='Owner').exists() or user.is_superuser


@login_required
@user_passes_test(is_owner)
def owner_dashboard(request):
    # Active loans
    loans = Loan.objects.filter(status__in=['pending', 'approved'])

    loans_data = []

    total_payable_sum = 0
    total_paid_sum = 0
    total_remaining_sum = 0
    total_profit_sum = 0

    for loan in loans:
        order_items = loan.order.orderitem_set.all()
        items_info = ", ".join([f"{item.item.id} (x{item.quantity})" for item in order_items])

        remaining = max(loan.total_payable - loan.total_paid, 0)
        profit = max(loan.total_paid - loan.loan_amount, 0)

        loans_data.append({
            'loan': loan,
            'total_payable': loan.total_payable,
            'total_paid': loan.total_paid,
            'remaining': remaining,
            'profit': profit,
            'items_info': items_info,
        })

        total_payable_sum += loan.total_payable
        total_paid_sum += loan.total_paid
        total_remaining_sum += remaining
        total_profit_sum += profit

    # Completed loans
    completed_loans_count = Loan.objects.filter(status='completed').count()
    active_loans_count = loans.count()

    analytics = {
        'total_payable': total_payable_sum,
        'total_paid': total_paid_sum,
        'total_remaining': total_remaining_sum,
        'total_profit': total_profit_sum,
        'active_loans': active_loans_count,
        'completed_loans': completed_loans_count,
    }

    return render(request, 'Loans/owner_dashboard.html', {
        'loans_data': loans_data,
        'analytics': analytics,
    })

@login_required
def loan_receipt(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id)  # fresh from DB
    return render(request, "Loans/loan_receipt.html", {"loan": loan})


@login_required
@user_passes_test(is_owner)
def approve_loan(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id)
    loan.status = "approved"
    loan.save()
    return redirect('owner_dashboard')

@login_required
@user_passes_test(is_owner)
def reject_loan(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id)
    loan.status = "rejected"
    loan.save()
    return redirect('owner_dashboard')

@login_required
@user_passes_test(is_owner)
def add_payment(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id)

    if request.method == 'POST':
        amount = float(request.POST.get('amount_paid'))

        remaining = loan.remaining_amount

        # Prevent overpayment
        if amount > remaining:
            amount = remaining

        Payment.objects.create(
            loan=loan,
            amount_paid=amount
        )

        if loan.is_completed:
            loan.status = "completed"
            loan.save()

        return redirect('owner_dashboard')

    return render(request, 'Loans/add_payment.html', {'loan': loan})

@login_required
def my_loans(request):
    loans = Loan.objects.filter(order__customer_name=request.user.username)
    return render(request, "Loans/my_loans.html", {"loans": loans})

from django.contrib.auth.decorators import login_required

@login_required
def profile_view(request):
    user = request.user
    # You can pass any info you want
    return render(request, 'Loans/profile.html', {'user': user})

@login_required
@user_passes_test(is_owner)
def completed_loans(request):
    loans = Loan.objects.filter(status="completed")
    return render(request, "Loans/completed_loans.html", {"loans": loans})