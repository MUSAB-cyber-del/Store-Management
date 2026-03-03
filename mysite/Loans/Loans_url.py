from django import urls, views
from django.urls import path

from . import views
urlpatterns = [
     path('create/<int:order_id>/', views.create_loan, name='create_loan'),
    path('list/', views.loan_list, name='loan_list'),
    path('detail/<int:loan_id>/', views.loan_detail, name='loan_detail'),
    path('payments/<int:loan_id>/', views.loan_payments, name='loan_payments'),
]