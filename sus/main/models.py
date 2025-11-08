from html import unescape
from tkinter.constants import CASCADE

from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    def __str__(self):
        return self.name


class Features(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    def __str__(self):
        return self.name

class Harakteristiki(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    def __str__(self):
        return self.name

class Product(models.Model):
    img = models.ImageField(upload_to='images/')
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    desc = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    date = models.DateTimeField(auto_now_add=True)
    updatedate = models.DateTimeField(auto_now = True)
    features = models.ManyToManyField(Features, blank=True)
    def __str__(self):
        return self.name

class HarValue(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='specs')
    spec = models.ForeignKey(Harakteristiki, on_delete=models.CASCADE)
    value = models.CharField(max_length=255)
    def __str__(self):
        return self.value




