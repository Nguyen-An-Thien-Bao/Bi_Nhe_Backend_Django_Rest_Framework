from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics

from products.models import Product, ProductVariant, Category
from products.serializers import ProductSerializer, ProductVariantSerializer, CategorySerializer
from .permissions import ProductPermission, CategoryPermission

# Create your views here.
class ProductList(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [ProductPermission]

    def perform_create(self, serializer):
        return super().perform_create(serializer)
    
class ProductVariantList(generics.ListCreateAPIView):
    queryset = ProductVariant.objects.all()
    serializer_class = ProductVariantSerializer
    permission_classes = [IsAuthenticated, ProductPermission]

    def perform_create(self, serializer):
        return super().perform_create(serializer)
    
class CategoryList(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated, CategoryPermission]

    def perform_create(self, serializer):
        return super().perform_create(serializer)