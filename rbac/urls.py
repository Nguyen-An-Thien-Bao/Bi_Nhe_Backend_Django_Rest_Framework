from django.urls import path
from .views import RegisterView, UserList
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("token/refresh", TokenRefreshView.as_view()), #refreshToken
    path("token/access", TokenObtainPairView.as_view()), #accessToken
    path("list/", UserList.as_view())
]