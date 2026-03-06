from django.db import models
from django.utils.text import slugify

# Create your models here.
class Category(models.Model):
    categoryName = models.CharField(max_length=50, unique=True, blank=False)

    def __str__(self):
        return f"{self.categoryName}"

class Product(models.Model):
    name = models.CharField(max_length=100, unique=True, blank=False)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    material = models.CharField(max_length=50)
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1

            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)

class ProductVariant(models.Model):
    SIZE_CHOICES = [
        ("S", "Small"),
        ("M", "Medium"),
        ("L", "Large"),
        ("XL", "Extra Large"),
    ]

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="variants")
    color = models.CharField(max_length=50)
    size = models.CharField(max_length=2, choices=SIZE_CHOICES)
    in_stock = models.IntegerField(default=0)
    description = models.CharField(max_length=255, blank=False)

    class Meta:
        unique_together = ["product", "size", "color"]