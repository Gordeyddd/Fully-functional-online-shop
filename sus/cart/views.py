from django.shortcuts import render, redirect, get_object_or_404
from main.models import *
from .models import *
from django.contrib.auth.models import User

def getcart(request):
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
    else:
        cart_id = request.session.get('cart_id')
        if cart_id:
            cart = Cart.objects.filter(id=cart_id).first()
        else:
            cart = Cart.objects.create()
            request.session['cart_id'] = cart.id
    return cart

def addtocart(request, productid):
    cart = getcart(request)
    product = get_object_or_404(Product, id= productid)
    newitem, created = Cartitems.objects.get_or_create(cart= cart, item= product)
    if not created:
        newitem.quantity += 1
    newitem.save()
    return redirect('cartdetail')

def subfromcart(request, productid):
    cart = getcart(request)
    product = get_object_or_404(Product, id= productid)
    item, created = Cartitems.objects.get_or_create(cart= cart, item= product)
    item.quantity -= 1
    item.save()
    if item.quantity < 1:
        item.delete()
    return redirect('cartdetail')

def delfromcart(request, productid):
    cart = getcart(request)
    product = get_object_or_404(Product, id= productid)
    cartitems = Cartitems.objects.filter(cart= cart, item= product).first()
    if cartitems:
        cartitems.delete()
    return redirect('cartdetail')

def cartdetail(request):
    cart = getcart(request)
    cartitems = cart.items.all()
    return render(request, 'cart/cartdetail.html', {'cart': cart, 'cartitems': cartitems})



