from django.urls import path
from .views import ProductList, ProductVariantList, CategoryList

urlpatterns = [
    path("list/", ProductList.as_view()),
    path("variants/", ProductVariantList.as_view()),
    path("category/", CategoryList.as_view()),

]