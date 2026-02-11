from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Comment
from .serializers import CommentSerializer
from django.shortcuts import get_object_or_404
from products.models import Product

class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user

class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def get_queryset(self):
        
        if self.action in ['destroy', 'update', 'partial_update']:
            return Comment.objects.all() 
        
        product_id = self.kwargs.get('product_pk')
        if product_id:
            return Comment.objects.filter(product_id=product_id)
        return Comment.objects.none()

    def perform_create(self, serializer):
        product_id = self.kwargs.get('product_pk')
    
        product = get_object_or_404(Product, id=product_id)
    
        serializer.save(user=self.request.user, product=product)


    def destroy(self):
        instance = self.get_object()
        
        self.perform_destroy(instance)
        
        return Response(
            {"msg": "Sharh muvaffaqiyatli o'chirildi."}, 
            status=status.HTTP_200_OK 
        )