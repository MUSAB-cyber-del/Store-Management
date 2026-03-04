from urllib import request
from django.views.generic import ListView, DetailView, View
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Items, Order, OrderItem
from Loans.models import Loan
  
def ItemListView(request):
    items = Items.objects.all()
    cart = request.session.get('cart', {})

    for item in items:
        item.selected_quantity = cart.get(str(item.id), 0)
        
    return render(request, 'Management/items_list.html',{'items': items})


def CreateOrderView(request, item_id):
    item = get_object_or_404(Items, id = item_id)

    if item.Item_Quantity <= 0:
        return render(request , 'Management/out_of_stock.html', {'item': item})
    
    cart = request.session.get('cart', {})

    if str(item_id) in cart:
        cart[str(item_id)] += 1
    else:
        cart[str(item_id)] = 1

    request.session['cart'] = cart
    return redirect('item_list')    


# def CheckoutView(request):

#     cart = request.session.get('cart', {})

#     if not cart:
#         return redirect('item_list')
    
#     order = Order.objects.create(
#         customer_name = request.user.username if request.user.is_authenticated else "Anonymous",
#         order_date = timezone.now()
#     )

#     total_price = 0
#     for item_id , quantity in cart.items():
#         item=get_object_or_404(Items,id=item_id)
#         if item.Item_Quantity >= quantity:
#             price = item.Sales_price if item.Sales_price > 0 else item.Item_price

#             OrderItem.objects.create(
#                 order = order,
#                 item=item,
#                 quantity = quantity,
#                 price_at_purchase = price
#             )
#             item.Item_Quantity -= quantity
#             item.save()
#             total_price += price * quantity
#     request.session['cart'] = {}
#     request.session.modified = True
#     return redirect('receipt', pk=order.id)

# Management/views.py (CheckoutView stays mostly same)
def CheckoutView(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('item_list')
    
    order = Order.objects.create(
        customer_name=request.user.username if request.user.is_authenticated else "Anonymous",
        order_date=timezone.now()
    )

    for item_id, quantity in cart.items():
        item = get_object_or_404(Items, id=item_id)
        if item.Item_Quantity >= quantity:
            price = item.Sales_price if item.Sales_price > 0 else item.Item_price
            OrderItem.objects.create(
                order=order,
                item=item,
                quantity=quantity,
                price_at_purchase=price
            )
            item.Item_Quantity -= quantity
            item.save()
    
    request.session['cart'] = {}
    request.session.modified = True

    # Redirect to receipt page where user can request loan
    return redirect('receipt', pk=order.id)

def ReceiptDetailView(request, pk):

    order = get_object_or_404(Order, pk=pk)

    order_items = order.orderitem_set.all()
    detailed_items = []

    for order_item in order_items:
        detailed_items.append({
            'item_name': order_item.item.Item_name,
            'purchased_quantity': order_item.quantity,
            'price': order_item.price_at_purchase,
            'remaining_stock': order_item.item.Item_Quantity,  
        })

    return render(request, 'Management/receipt.html', {
        'order': order,
        'order_items': detailed_items,
        'customer_name': order.customer_name,
        'total_price': order.total_price(),
        'order_date': order.order_date,
    })


def CartView(request):

    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0

    for item_id, quantity in cart.items():
        item = get_object_or_404(Items, id=item_id)

        price = item.Sales_price if item.Sales_price > 0 else item.Item_price
        item_total = price * quantity

        cart_items.append({
            'id': item.id,
            'name': item.Item_name,
            'price': price,
            'quantity': quantity,
            'total': item_total,
            'remaining_stock': item.Item_Quantity
        })

        total_price += item_total

    return render(request, 'Management/cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })


def RemoveCartItemView(request, item_id):

    cart = request.session.get('cart', {})

    if str(item_id) in cart:
        cart[str(item_id)] -= 1
        if cart[str(item_id)] <= 0:
            del cart[str(item_id)]
    
    request.session['cart'] = cart

    return redirect('cart')

