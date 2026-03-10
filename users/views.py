from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.core.exceptions import ValidationError
from django.contrib import messages
from .services import sing_up_services, sing_in_services, logut_services

# Create your views here.

def sing_up_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            sing_up_services(data['username'], data['password'])
            return redirect('home_page')
    else:
        form = UserCreationForm()
    return render(request, 'users/sing_up.html', {'form':form})

def sing_in_user(request):
    if request.method == 'POST':
        u_name = request.POST.get('username')
        p_word = request.POST.get('password')

        try:
            sing_in_services(request, u_name, p_word)

            messages.success(request, 'Ви успішно ввійшли ')
            return redirect('home_page')
        except ValidationError as e:
            messages.error(request, e.message)
    else:
        form = AuthenticationForm()

    return render(request, 'users/sing_in.html', {'form' : form})

def logut_user(request):
    if request.method == 'POST':
        logut_services(request=request)
        return render('home_page')