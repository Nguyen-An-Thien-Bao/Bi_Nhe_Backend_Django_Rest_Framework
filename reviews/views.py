from rest_framework import generics
from config.pagination import DefaultPagination
from config.permissions import ReadOnlyOrAuthenticated, OwnerOrAdminPermission
from reviews.models import Review
from reviews.permissions import ReviewPermission
from reviews.serializers import ReviewSerializer
from rest_framework.permissions import IsAuthenticated


# Create your views here.
class ReviewList(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [ReadOnlyOrAuthenticated]
    pagination_class = DefaultPagination
    
class MyReviewList(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [ReadOnlyOrAuthenticated]
    pagination_class = DefaultPagination

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated and user.role in ["staff", "admin"]:
            return Review.objects.all()

        if user.is_authenticated:
            return Review.objects.filter(customer=user.id)

        return Review.objects.none()

class ReviewDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [OwnerOrAdminPermission]
