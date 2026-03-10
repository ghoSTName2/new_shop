from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import Orderd, Cart
import json
from menu.models import Product
from .services import create_order
# Create your views here.

@login_required
def order_page(request):
    products = Product.objects.all()

    cart, created = Cart.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        action = request.POST['action_type']
        product_id = request.POST.get('product_id')

        if action == 'add':
            current_items = list(cart.items)
            current_items.append(product_id)
            cart.items = current_items
            cart.save()

        elif action == 'make':
            if cart.items:
                create_order(user=request.user, order_items=cart.items)
                cart.items = []
                cart.save()
            return redirect('check_order')

    history = Orderd.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'order/order.html', {
        'products': products,
        'cart': cart,
        'history': history,
    })

def check_order(request):

    order_pool = Orderd.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'order/order_page.html', {'order_pool':order_pool})

