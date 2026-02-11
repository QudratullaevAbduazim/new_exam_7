from django.urls import path
from .views import CommentViewSet

urlpatterns = [
    path('product/<int:product_pk>/', CommentViewSet.as_view({'get': 'list', 'post': 'create'}), name='product-comments'),   
    path('<int:pk>/', CommentViewSet.as_view({'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}), name='comment-detail'),
]