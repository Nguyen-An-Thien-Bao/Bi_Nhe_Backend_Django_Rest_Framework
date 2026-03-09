from django.urls import path
from .views import ProductList, ProductVariantList, CategoryList, ProductDetail, ProductVariantDetail

urlpatterns = [
    path("", ProductList.as_view()),
    path("variants/", ProductVariantList.as_view()),
    path("variants/<int:pk>", ProductVariantDetail.as_view()),
    path("category/", CategoryList.as_view()),
    path("<int:pk>", ProductDetail.as_view())
]