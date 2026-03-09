from rest_framework import serializers
from products.models import Product
from reviews.models import Review
from rbac.models import User

class ReviewSerializer(serializers.ModelSerializer):
    customer = User.objects.filter(role="customer")
    product = Product.objects.all()

    class Meta:
        model = Review
        fields = "__all__"

    def create(self, validated_data):
        return super().create(validated_data)