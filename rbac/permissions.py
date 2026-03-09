from rest_framework.permissions import BasePermission, SAFE_METHODS
class RegisterPermission(BasePermission):
    def has_permission(self, request, view):
        if request.method not in SAFE_METHODS:
            if request.user.is_authenticated and request.user.role in ["admin", "staff"]:
                return True
            else:
                return False
        return True

    def has_object_permission(self, request, view, obj):
        return (
                request.user.is_authenticated and
                request.user.role in ["admin", "staff"]
        )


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