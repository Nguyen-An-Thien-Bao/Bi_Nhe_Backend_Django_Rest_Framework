from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics

from config.pagination import DefaultPagination
from config.permissions import IsAdminOrStaffOrReadOnly
from products.filters import ProductFilter, ProductVariantFilter
from products.models import Product, ProductVariant, Category
from products.serializers import ProductSerializer, ProductVariantSerializer, CategorySerializer, ProductVariantDetailSerializer

# Create your views here.
class ProductList(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrStaffOrReadOnly]
    filterset_class = ProductFilter
    search_fields = ["name"]
    pagination_class = DefaultPagination

    def perform_create(self, serializer):
        return super().perform_create(serializer)
    
class ProductVariantList(generics.ListCreateAPIView):
    queryset = ProductVariant.objects.all()
    serializer_class = ProductVariantSerializer
    permission_classes = [IsAdminOrStaffOrReadOnly]
    filterset_class = ProductVariantFilter
    search_fields = ["color"]
    pagination_class = DefaultPagination

    def perform_create(self, serializer):
        return super().perform_create(serializer)
    
class ProductVariantDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProductVariant.objects.all()
    serializer_class = ProductVariantDetailSerializer
    permission_classes = [IsAdminOrStaffOrReadOnly]

    def perform_create(self, serializer):
        return super().perform_create(serializer)
    
class CategoryList(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrStaffOrReadOnly]

    def perform_create(self, serializer):
        return super().perform_create(serializer)
    

class ProductDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrStaffOrReadOnly]
