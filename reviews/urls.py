from django.urls import path
from .views import ReviewList, ReviewDetail, MyReviewList

urlpatterns = [
    path("", ReviewList.as_view()),
    path("my/", MyReviewList.as_view()),
    path("<int:pk>", ReviewDetail.as_view())
]