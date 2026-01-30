# users/permissions.py

from rest_framework.permissions import BasePermission
from project_backend.users.models import UserRole


class HasUserRole(BasePermission):
    """
    Base permission class for role-based access control.

    Child classes must define:
        allowed_roles = [UserRole.ADMIN, UserRole.VENDOR, ...]
    """
    allowed_roles = []

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role in self.allowed_roles
        )


class IsAdminUserRole(HasUserRole):
    """
    Allows access only to ADMIN users.
    """
    allowed_roles = [UserRole.ADMIN]


class IsVendorUserRole(HasUserRole):
    """
    Allows access only to VENDOR users.
    """
    allowed_roles = [UserRole.VENDOR]


class IsAdminOrVendor(HasUserRole):
    """
    Allows access to ADMIN or VENDOR users.
    Useful for product management.
    """
    allowed_roles = [UserRole.ADMIN, UserRole.VENDOR]


class CanCreateOtherAdmin(HasUserRole):
    """
    Allows only ADMIN users to create other admins.
    Explicit permission for sensitive operations.
    """
    allowed_roles = [UserRole.ADMIN]


# NOTE:
# - CUSTOMER and GUEST permissions are handled implicitly
#   by NOT granting access unless explicitly allowed.
# - Object-level permissions (e.g. vendor owns product)
#   will be added later using has_object_permission().
