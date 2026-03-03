from django.db import models
from django.utils import timezone
import datetime
# Create your models here.

class Items(models.Model):
    Item_name = models.CharField(max_length=200)
    Item_price = models.FloatField(default=0.0)
    Sales_price = models.FloatField(default=0.0)
    Item_description = models.CharField(max_length=200)
    Item_Quantity = models.IntegerField(default=0)
    date_added = models.DateTimeField(default=timezone.now)

    def __str__(self): 
        return self.Item_name
    
    def was_added_recently(self):
        return self.date_added >= timezone.now() - datetime.timedelta(days=1)
    
    def Quantity_status(self):
        if self.Item_Quantity > 10:
            return "In Stock"
        elif self.Item_Quantity > 0:
            return "Low Stock"
        else:
            return "Out of Stock"

class Order(models.Model):
    customer_name = models.CharField(max_length=200)
    order_date = models.DateTimeField(default=timezone.now)

    def total_price(self):
        return sum(item.quantity * item.price_at_purchase for item in self.orderitem_set.all())

    def __str__(self):
        return f"Order #{self.id}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    item = models.ForeignKey(Items, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    price_at_purchase = models.FloatField()
    

    def __str__(self):
        return self.item.Item_name





    