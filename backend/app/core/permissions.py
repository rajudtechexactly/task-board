"""Small questions about the role of a user.

The roles, from highest to lowest:  super_admin > admin > member
"""
from app.models.user import User, UserRole


def is_super_admin(user: User) -> bool:
    return user.role == UserRole.SUPER_ADMIN


def is_admin(user: User) -> bool:
    """A super admin can do everything an admin can, so both return True."""
    return user.role == UserRole.ADMIN or user.role == UserRole.SUPER_ADMIN
