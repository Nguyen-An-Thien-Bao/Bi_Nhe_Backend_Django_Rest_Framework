from django.contrib import admin

from products.models import Product, ProductVariant, Category

# Register your models here.
admin.site.register(Product)
admin.site.register(ProductVariant)
admin.site.register(Category)

