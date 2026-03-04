from django.urls import path
from . import views

urlpatterns = [
    path('items/', views.ItemListView, name='item_list'),
    path('order/<int:item_id>/', views.CreateOrderView, name='create_order'),
    path('cart/', views.CartView, name='cart'),
    path('cart/remove/<int:item_id>/', views.RemoveCartItemView, name='remove_cart_item'),
    path('checkout/', views.CheckoutView, name='checkout'),
    path('receipt/<int:pk>/', views.ReceiptDetailView, name='receipt'),  
]