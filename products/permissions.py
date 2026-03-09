from rest_framework.permissions import BasePermission, SAFE_METHODS

# class ProductDetailPermission(BasePermission):
#     def has_permission(self, request, view):
#         if request.method == "POST" and (request.user.is_authenticated and request.user.role in ["admin", "staff"]):
#             return True
#         else: return False
    
#     def has_object_permission(self, request, view, obj):
#         # GET detail -> ai cũng xem được
#         if request.method in SAFE_METHODS:
#             return True

#         # update / delete
#         return (
#             request.user.is_authenticated and
#             request.user.role in ["admin", "staff"]
#         )

class ProductPermission(BasePermission):
    def has_permission(self, request, view):
        # GET, HEAD, OPTIONS -> ai cũng dùng được
        if request.method in SAFE_METHODS:
            return True

        # POST -> cần login + role
        return (
            request.user.is_authenticated and
            request.user.role in ["admin", "staff"]
        )

    def has_object_permission(self, request, view, obj):
        # GET detail -> ai cũng xem được
        if request.method in SAFE_METHODS:
            return True

        # update / delete
        return (
            request.user.is_authenticated and
            request.user.role in ["admin", "staff"]
        )


class CategoryPermission(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role in ["admin", "staff"]
        )
    
    def has_object_permission(self, request, view, obj):
        return (
            request.user.is_authenticated and
            request.user.role in ["admin", "staff"]
        )