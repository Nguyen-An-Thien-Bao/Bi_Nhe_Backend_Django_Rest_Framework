from django.shortcuts import render
from rest_framework import generics

from config.permissions import IsAdminOrStaffOrReadOnly
from rbac.models import User
from rbac.permissions import RegisterPermission, UserPermission
from rbac.serializers import RegisterSerializer, UserSerializer

# Create your views here.
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [RegisterPermission]

    def perform_create(self, serializer):
        return super().perform_create(serializer)

class UserList(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [UserPermission]

class UserDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminOrStaffOrReadOnly]