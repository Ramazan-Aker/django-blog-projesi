from django.shortcuts import render, redirect
from .forms import registerForm, loginForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout

# Create your views here.
def register(request):
    form = registerForm(request.POST or None)
    if form.is_valid():
        username = form.cleaned_data.get("username")
        email = form.cleaned_data.get("email")
        password = form.cleaned_data.get("password")
        newUser = User(username=username, email=email)
        newUser.set_password(password)
        newUser.save()
        login(request, newUser)
        messages.info(request, "Başarıyla kayıt oldunuz.")
        
        return redirect("index")  
    
    
    context = {
        "form": form
    }
    return render(request, "register.html", context)


def user_login(request):
    form = loginForm(request.POST or None)
    context = {
        "form": form    
    }
    if form.is_valid():
        username = form.cleaned_data.get("username")
        password = form.cleaned_data.get("password")
        user = authenticate(username=username, password=password)
        if user is None:
            messages.info(request, "Kullanıcı adı veya şifre hatalı.")
            return render(request, 'login.html', context)
        messages.success(request, "Başarıyla giriş yaptınız.")
        login(request, user)
        return redirect("index")
    return render(request, 'login.html', context)



def user_logout(request):
    logout(request)
    messages.success(request, "Başarıyla çıkış yaptınız.")
    return redirect("index")
