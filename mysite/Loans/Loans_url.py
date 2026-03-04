# Loans/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('request/<int:order_id>/', views.request_loan, name='request_loan'), 
    path('list/', views.loan_list, name='loan_list'),
    path('detail/<int:loan_id>/', views.loan_detail, name='loan_detail'),
    path('payments/<int:loan_id>/', views.loan_payments, name='loan_payments'),
     path('dashboard/', views.owner_dashboard, name='owner_dashboard'),
    path('loan/<int:loan_id>/approve/', views.approve_loan, name='approve_loan'),
    path('loan/<int:loan_id>/reject/', views.reject_loan, name='reject_loan'),
    path('loan/<int:loan_id>/add_payment/', views.add_payment, name='add_payment'),
    path('my_loans/', views.my_loans, name='my_loans'),  # for customer
    path('profile/', views.profile_view, name='profile'),
    path('dashboard/completed/', views.completed_loans, name='completed_loans'),
    path('loan/<int:loan_id>/receipt/', views.loan_receipt, name='loan_receipt'),
]
