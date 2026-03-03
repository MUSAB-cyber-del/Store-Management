from django.urls import path
from .views import CartView, CheckoutView, ItemListView, CreateOrderView, ReceiptDetailView, RemoveCartItemView
from Loans.views import create_loan, loan_list, loan_detail, loan_payments
urlpatterns = [
    path('itemList/', ItemListView, name='item_list'),
    path('order/<int:item_id>/', CreateOrderView, name='create_order'),
    path('receipt/<int:pk>/', ReceiptDetailView, name='receipt'),
    path('checkout/', CheckoutView, name='checkout'),
    path('cart/', CartView, name='cart'),
    path('cart/remove/<int:item_id>/', RemoveCartItemView, name='remove_cart_item'),
    path('loan/create/<int:order_id>/', create_loan, name='create_loan'),
    path('loan/list/', loan_list, name='loan_list'),    
    path('loan/detail/<int:loan_id>/', loan_detail, name='loan_detail'),
    path('loan/payments/<int:loan_id>/', loan_payments, name='loan_payments'),
    
]
