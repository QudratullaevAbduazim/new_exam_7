from django.urls import path
from .views import ProductListCreateView, ProductDetailUpdateDeleteView, CategoryListCreateView, CategoryDetailUpdateDeleteView

urlpatterns = [
    path('products/', ProductListCreateView.as_view(), name='product-list'),    
    path('products/<int:pk>/', ProductDetailUpdateDeleteView.as_view(), name='product-detail'),
    path('category-create-list/', CategoryListCreateView.as_view()),
    path('category/update/delete/detail/<int:pk>/', CategoryDetailUpdateDeleteView.as_view())
    
    
]