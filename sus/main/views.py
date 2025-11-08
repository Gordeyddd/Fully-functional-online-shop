from django.http import HttpResponse, HttpResponsePermanentRedirect
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from pyexpat import features

from main.models import *


def main(request):
    products = Product.objects.all()
    cats = Category.objects.all()
    featuress = Features.objects.all()
    harakt = Harakteristiki.objects.all()
    harval = HarValue.objects.all()
    return render(request, 'main/main.html', {"products" : products, "cats" : cats, "featuress" : featuress,"harakt" : harakt, "harval" : harval})


def cat(request, cat_id):
    product = get_object_or_404(Product.objects.prefetch_related('specs__spec'), slug=cat_id)
    specs = [(i.spec.name, i.value) for i in product.specs.all()]
    return render(request, 'main/main2.html', {"product": product, "specs" : specs})

def catpage(request, category):
    mycat = get_object_or_404(Category, slug=category)
    products = mycat.products.all()
    cats = Category.objects.all()
    return render(request, 'main/catpage.html', {"mycat": mycat, "products": products, "cats" : cats})





