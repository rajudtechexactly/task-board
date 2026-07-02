from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import ConflictException, UnauthorizedException
from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.models.user import User, UserRole
from app.repositories.user import UserRepository
from app.schemas.auth import AuthResponse
from app.schemas.user import UserCreate


class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.users = UserRepository(db)

    def _initial_role(self, email: str) -> UserRole:
        # A configured email is always promoted to super admin.
        configured = settings.SUPER_ADMIN_EMAIL.strip().lower()
        if configured and email.strip().lower() == configured:
            return UserRole.SUPER_ADMIN
        # Otherwise the first registered user becomes admin; the rest are members.
        return UserRole.ADMIN if self.users.count() == 0 else UserRole.MEMBER

    def register(self, data: UserCreate) -> AuthResponse:
        if self.users.get_by_email(data.email):
            raise ConflictException("A user with this email already exists")

        role = self._initial_role(data.email)

        user = User(
            name=data.name,
            email=data.email,
            password_hash=hash_password(data.password),
            role=role,
        )
        user = self.users.create(user)
        token = create_access_token(user.id)
        return AuthResponse(access_token=token, user=user)

    def login(self, email: str, password: str) -> AuthResponse:
        user = self.users.get_by_email(email)
        if not user or not verify_password(password, user.password_hash):
            raise UnauthorizedException("Invalid email or password")
        token = create_access_token(user.id)
        return AuthResponse(access_token=token, user=user)
