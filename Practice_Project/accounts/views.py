from django.shortcuts import render, redirect
from django.contrib.auth.models import User,auth
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
def register(request):
    if request.method == "POST":
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        if password == confirm_password:
            if User.objects.filter(username=username).exists():
                messages.info(request, "User already exists")
                return redirect("register")
            elif User.objects.filter(email=email).exists():
                messages.info(request, "Email already exists")
                return redirect("register")
            user = User.objects.create_user(username=username, email=email, password=password)
            user.first_name = first_name
            user.last_name = last_name
            user.save()
            messages.info(request, "User created successfully")
            return redirect("login")
        else:
            messages.info(request, "Passwords do not match")
            return redirect("register")
    return render(request, "register.html")

def login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)
            return redirect("home")
        else:
            messages.info(request, "Invalid credentials")
            return redirect("login")
    return render(request, "login.html")

def logout(request):
    auth.logout(request)
    return redirect("login")
