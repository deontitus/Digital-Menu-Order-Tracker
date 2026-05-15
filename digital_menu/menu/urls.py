from django.urls import path
from .views import MenuListView, CreateOrderView

urlpatterns = [
    path('menu/', MenuListView.as_view()),
    path('order/', CreateOrderView.as_view()),
]