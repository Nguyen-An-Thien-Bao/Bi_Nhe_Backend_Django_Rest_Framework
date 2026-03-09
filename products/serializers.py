from rest_framework import serializers
from products.models import Product, ProductVariant, Category
from reviews.serializers import ReviewSerializer


class ProductVariantSerializer(serializers.ModelSerializer):
    product = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = ProductVariant
        fields = "__all__"


class ProductSerializer(serializers.ModelSerializer):
    variants = ProductVariantSerializer(many=True)
    reviews = ReviewSerializer(many=True)
    class Meta:
        model = Product
        fields = "__all__"

    def create(self, validated_data):
        variants_data = validated_data.pop("variants")
        product = Product.objects.create(**validated_data)

        for variant in variants_data:
            ProductVariant.objects.create(product=product, **variant)

        return product
    

class CategorySerializer(serializers.ModelSerializer):
    products = ProductSerializer(read_only=True, many=True)
    class Meta:
        model = Category
        fields = "__all__"

    def create(self, validated_data):
        return super().create(validated_data)


# Get Product Detail For Variant Detail View
class ProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "price",
            "material",
            "slug",
            "category",
            "created_at"
        ]
    
class ProductVariantDetailSerializer(serializers.ModelSerializer):
    product = ProductDetailSerializer(read_only=True)
    class Meta:
        model = ProductVariant
        fields = "__all__"