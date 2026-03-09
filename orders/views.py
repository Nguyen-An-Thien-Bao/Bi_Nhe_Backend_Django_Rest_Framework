from django.shortcuts import render
from rest_framework import generics
from config.permissions import OwnerOrAdminPermission
from orders.models import Order, OrderItem
from orders.serializers import OrderItemSerializer, OrderSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated

# Create your views here.
# class OrderList(generics.ListCreateAPIView):
#     queryset = Order.objects.all()
#     serializer_class = OrderSerializer

#     def perform_create(self, serializer):
#         serializer.save(customer=self.request.user)
    
# class OrderItemList(generics.ListCreateAPIView):
#     queryset = OrderItem.objects.all()
#     serializer_class = OrderItemSerializer

#     def perform_create(self, serializer):
#         return super().perform_create(serializer)

class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if(user.role in ["staff", "admin"]):
            return Order.objects.all()
        return Order.objects.filter(customer=user.id)


class OrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [OwnerOrAdminPermission]

    def get_queryset(self):
        user = self.request.user
        if(user.role in ["staff", "admin"]):
            return Order.objects.all()
        return Order.objects.filter(customer=user.id)