from rest_framework.permissions import BasePermission, SAFE_METHODS
class RegisterPermission(BasePermission):
    def has_permission(self, request, view):
        if request.method not in SAFE_METHODS:
            return (
                request.user.is_authenticated and
                request.user.role in ["admin", "staff"]
            )
        return True


class UserPermission(BasePermission):
    def has_permission(self, request, view):
        if request.method == "GET":
            return (
                request.user.is_authenticated and
                request.user.role in ["admin", "staff"]
            )

        return (
            request.user.is_authenticated and
            request.user.role in ["admin", "staff"]
        )

    def has_object_permission(self, request, view, obj):
        return (
            request.user.is_authenticated and
            request.user.role in ["admin", "staff"]
        )