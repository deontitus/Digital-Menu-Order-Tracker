from django.shortcuts import render

from rest_framework.generics import ListAPIView, CreateAPIView
from .models import MenuItem, Order
from .serializers import MenuItemSerializer, OrderSerializer



class MenuListView(ListAPIView):
    queryset = MenuItem.objects.filter(available=True)
    serializer_class = MenuItemSerializer



class CreateOrderView(CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer