"""Central role/permission helpers.

Role hierarchy (highest to lowest):
    super_admin  >  admin  >  member

Super admins have every admin capability plus user management
(promoting/demoting other users).
"""
from app.models.user import User, UserRole


def is_super_admin(user: User) -> bool:
    return user.role == UserRole.SUPER_ADMIN


def is_admin(user: User) -> bool:
    """True for admins and super admins (super admin is a superset of admin)."""
    return user.role in (UserRole.ADMIN, UserRole.SUPER_ADMIN)
