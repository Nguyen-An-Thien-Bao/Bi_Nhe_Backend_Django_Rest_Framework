from rest_framework import serializers
from rbac.models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "role", "username", "email", "password"]
        # fields = "__all__"

    def create(self, validated_data):
        request = self.context["request"]
        if not request.user.is_authenticated:
            validated_data["role"] = "customer"

        elif request.user.role != "admin":
            validated_data["role"] = "customer"

        user = User.objects.create_user(
            email=validated_data["email"],
            username=validated_data["username"],
            password=validated_data["password"]
        )
        return user
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "role", "username", "email", "password"]