from django.shortcuts import render, redirect
from .models import Product
from order.models import Orderd

# Create your views here.

def menu(request):
    products = Product.objects.select_related('category').order_by('category')
    return render(request, 'menu/menu.html', {'products': products})