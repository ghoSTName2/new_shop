from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart')
    items = models.JSONField(default=list)


class Orderd(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    order_items = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)
