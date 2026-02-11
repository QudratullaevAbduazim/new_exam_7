from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import Order, OrderItem
from .serializers import OrderSerializer
from cart.models import Cart
from products.models import Product
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import Order   

class CreateOrderView(generics.CreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = OrderSerializer

    def post(self, request):
        user = request.user
        
        try:
            cart = Cart.objects.get(user=user)
        except Cart.DoesNotExist:
            return Response({"error": "Savat topilmadi"}, status=status.HTTP_404_NOT_FOUND)

        if not cart.items.exists():
            return Response({"error": "Savat bo'sh"}, status=status.HTTP_400_BAD_REQUEST)

        order = Order.objects.create(user=user)
        total_price = 0

        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                price=item.product.price,
                quantity=item.quantity
            )
            total_price += item.product.price * item.quantity

        order.total_price = total_price
        order.save()
        
        cart.items.all().delete()
        
        return Response({
            "message": "Buyurtma yaratildi",
            "order_id": order.id,
            "total_price": order.total_price
        }, status=status.HTTP_201_CREATED)

class OrderListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = OrderSerializer

    def get_queryset(self):
        if self.request.user.is_staff:  
            return Order.objects.all()
        return Order.objects.filter(user=self.request.user)
    
    


class CancelOrderView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        try:
            order = Order.objects.get(pk=pk, user=request.user)
            
            if order.status == 'delivered':
                return Response({"detail": "Yetkazib berilgan buyurtmani bekor qilib bo'lmaydi."}, status=status.HTTP_400_BAD_REQUEST)
            
            order.status = 'cancelled' 
            order.save()
            return Response({"detail": "Buyurtma bekor qilindi."}, status=status.HTTP_200_OK)
            
        except Order.DoesNotExist:
            return Response({"detail": "Buyurtma topilmadi."}, status=status.HTTP_404_NOT_FOUND)