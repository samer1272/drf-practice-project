from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Everyone can view a store, but only its owner can change or delete it.
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user