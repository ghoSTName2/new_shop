from django.urls import path
from order import views

urlpatterns = [
    path('', views.order_page, name='order_page'),
    path('order_page', views.check_order, name='check_order'),
]