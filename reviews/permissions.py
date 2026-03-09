from rest_framework.permissions import BasePermission, SAFE_METHODS
from django.template.context_processors import request

class ReviewPermission(BasePermission):
    # def has_permission(self, request, view):
    #     if not request.method in SAFE_METHODS:
    #         if not request.user.is_authenticated:
    #             return False
    #         elif (request.user.is_authenticated and request.user.role in ["admin", "staff"]):
    #             return True
    #     return True
    
    # def has_object_permission(self, request, view, obj):
    #     if not request.method in SAFE_METHODS:
    #         if not request.user.is_authenticated:
    #             return False
    #         elif (request.user.is_authenticated and request.user.role in ["admin", "staff"]):
    #             return True
    #     return True
    def has_permission(self, request, view):
        if request.method == "POST":
            return request.user.is_authenticated
        return True
    
    def has_object_permission(self, request, view, obj):
        if not request.method in SAFE_METHODS:
            return (request.user.id == obj.customer.id or request.user.role in ["admin", "staff"])
        return True