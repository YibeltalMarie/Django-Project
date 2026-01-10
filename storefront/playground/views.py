from django.shortcuts import render
from django.http import HttpResponse
from django.core.exceptions import ObjectDoesNotExist
from django.db import transaction
from django.db.models import Count, Sum, Avg, Max, Min, Q, F, Value, Case, When, CharField, IntegerField
from django.db.models.functions import Concat
from django.contrib.contenttypes.models import ContentType
from store.models import Product, OrderItem, Order, Customer, Collection
from tags.models import TaggedItem

# Create your views here.

def say_hello(request):
    with transaction.atomic():
        order = Order()
        order.customer_id = 1
        order.save()

        item = OrderItem()
        item.order = order
        item.product_id = 2
        item.quantity = 2
        item.unit_price = 10
        item.save()


    
    return render(request, 'hello.html', {'name': "Yibeltal"})