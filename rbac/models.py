from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    ROLE_CHOICES = (
        ("admin", "Admin"),
        ("staff", "Staff"),
        ("customer", "Customer")
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="customer")
    email = models.EmailField(max_length=50, unique=True, blank=False)
    username = models.CharField(max_length=75, unique=True)


    def __str__(self):
        return f"{self.role} - {self.email} - {self.username}"