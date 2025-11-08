from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

def registerview(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Пользователь занят')
        else:
            user = User.objects.create_user(username= username, password= password)
            login(request, user)
            return redirect('main')
    return render(request, 'users/register.html')

def loginview(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username= username, password= password)
        if user:
            login(request, user)
            return redirect('main')
        else:
            messages.error(request, 'Несовпадение логина и пароля')
    return render(request, 'users/login.html')

def logoutview(request):
    logout(request)
    return redirect('main')
