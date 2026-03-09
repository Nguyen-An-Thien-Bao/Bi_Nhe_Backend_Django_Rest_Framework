# from django.db import models

# from products.models import Product
# from rbac.models import User

# # Create your models here.
# class Review(models.Model):
#     customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews")
#     product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="reviews")
#     comment = models.TextField(max_length=500, blank=False)
#     rate = models.PositiveSmallIntegerField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     class Meta:
#         unique_together = ["customer", "product"]

#     def __str__(self):
#         return f"{self.customer} review {self.product}"