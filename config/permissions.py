from rest_framework.permissions import BasePermission, SAFE_METHODS

class OwnerOrAdminPermission(BasePermission):
    # just allow admin or staff to update or delete
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        return (
            obj.customer.id == request.user.id
            or request.user.role == "admin"
        )
    
class ReadOnlyOrAuthenticated(BasePermission):
    # GET: public, others needs to login
    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return True

        return request.user.is_authenticated
    

class IsAdminOrStaffOrReadOnly(BasePermission):
    # admin and staff have full permissions, other just read only
    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return True

        return (
            request.user.is_authenticated
            and request.user.role in ["staff", "admin"]
        )