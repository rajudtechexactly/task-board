"""Checks that run BEFORE a route function ("deps" = dependencies).

A route asks for them with Depends(...). If a check raises an exception, the
route function does not run and the user gets the error.
"""
from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.exceptions import ForbiddenException, UnauthorizedException
from app.core.permissions import is_super_admin
from app.core.security import decode_access_token
from app.database.session import get_db
from app.models.user import User
from app.repositories.user import UserRepository

# Reads the "Authorization: Bearer <token>" header of the request.
# auto_error=False: if the header is missing, give us None and let us decide.
bearer = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
) -> User:
    """Find out who is calling the API. Used by every route that needs login."""
    if credentials is None:
        raise UnauthorizedException("Not authenticated")

    user_id = decode_access_token(credentials.credentials)
    if user_id is None:
        raise UnauthorizedException("Invalid or expired token")

    user = UserRepository(db).get(user_id)
    if user is None:
        raise UnauthorizedException("User no longer exists")

    return user


def require_super_admin(current_user: User = Depends(get_current_user)) -> User:
    """Same as get_current_user, but only super admins may pass."""
    if not is_super_admin(current_user):
        raise ForbiddenException("Super admin privileges required")
    return current_user
