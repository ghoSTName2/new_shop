from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.core.exceptions import ValidationError

def sing_up_services(username, password):
    user = User.objects.create_user(username=username, password=password)
    return user

def sing_in_services(request, username, password):
    user = authenticate(request, username=username, password=password)

    if user is None:
        raise ValidationError('Невірний логін або пароль')

    if not user.is_active:
        raise ValidationError('Акаунт дезактивовано')

    login(request, user)
    return user

def logut_services(request):
    logout(request=request)


