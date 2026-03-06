from django.shortcuts import render
from rest_framework import generics

from rbac.models import User
from rbac.permissions import RegisterPermission, UserPermission
from rbac.serializers import RegisterSerializer, UserSerializer

# Create your views here.
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [RegisterPermission]

class UserList(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [UserPermission]