from rest_framework import serializers

from orders.models import Order, OrderItem
from products.models import ProductVariant
from products.serializers import ProductVariantSerializer

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ["id", "product_variant", "quantity"]


class OrderSerializer(serializers.ModelSerializer):

    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ["id", "customer", "status", "items", "created_at"]

    def create(self, validated_data):
        items_data = validated_data.pop("items")

        order = Order.objects.create(**validated_data)


        for item in items_data:
            order_item = OrderItem.objects.create(
                order=order,
                product_variant=item["product_variant"],
                quantity=item["quantity"],
            )
        order.save()

        return order