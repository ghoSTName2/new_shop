from order.models import Orderd

def create_order(user, order_items):
    order = Orderd.objects.create(user=user, order_items=order_items)
    return order