# urls.py
from django.urls import path
from .views import CreateOrderView, OrderListView, CancelOrderView

urlpatterns = [
    path('create/', CreateOrderView.as_view(), name='create-order'),
    path('', OrderListView.as_view(), name='order-list'),
    path('<int:pk>/cancel/', CancelOrderView.as_view(), name='cancel-order'), 
]