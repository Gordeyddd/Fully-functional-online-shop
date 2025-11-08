from django.db import models
from django.contrib.auth.models import User
from main.models import *


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    data = models.DateTimeField(auto_now_add=True)

    def totalprice(self):
        return sum( i.total() for i in self.items.all() )

    def __str__(self):
        return self.name


class Cartitems(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    item = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total(self):
        return self.item.price*self.quantity
