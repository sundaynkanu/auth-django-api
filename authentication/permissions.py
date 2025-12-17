from rest_framework.permissions import BasePermission
from .role import Role

class IsAdminOrSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role in [Role.ADMIN, Role.SUPER_ADMIN]
        )
    


# class IsFoodItemOwnerOrSuperAdmin(BasePermission):
#     """
#     Admin can update/delete only their own food items
#     Super admin can update/delete any food item
#     """

#     def has_object_permission(self, request, view, obj):
#         if not request.user.is_authenticated:
#             return False

#         if request.user.role == Role.SUPER_ADMIN:
#             return True

#         return (
#             request.user.role == Role.ADMIN and
#             obj.owner == request.user
#         )

