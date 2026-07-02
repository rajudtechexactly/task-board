from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.exceptions import ForbiddenException, UnauthorizedException
from app.core.permissions import is_admin, is_super_admin
from app.core.security import decode_access_token
from app.database.session import get_db
from app.models.user import User
from app.repositories.user import UserRepository

security = HTTPBearer(auto_error=False)

DbSession = Annotated[Session, Depends(get_db)]


def get_current_user(
    db: DbSession,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(security)],
) -> User:
    if credentials is None:
        raise UnauthorizedException("Not authenticated")

    subject = decode_access_token(credentials.credentials)
    if subject is None:
        raise UnauthorizedException("Invalid or expired token")

    try:
        user_id = int(subject)
    except (TypeError, ValueError):
        raise UnauthorizedException("Invalid token subject")

    user = UserRepository(db).get(user_id)
    if user is None:
        raise UnauthorizedException("User no longer exists")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def require_admin(current_user: CurrentUser) -> User:
    if not is_admin(current_user):
        raise ForbiddenException("Admin privileges required")
    return current_user


AdminUser = Annotated[User, Depends(require_admin)]


def require_super_admin(current_user: CurrentUser) -> User:
    if not is_super_admin(current_user):
        raise ForbiddenException("Super admin privileges required")
    return current_user


SuperAdminUser = Annotated[User, Depends(require_super_admin)]
