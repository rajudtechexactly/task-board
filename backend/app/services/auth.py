from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import ConflictException, UnauthorizedException
from app.core.security import create_access_token, hash_password, verify_password
from app.models.user import User, UserRole
from app.repositories.user import UserRepository
from app.schemas.auth import LoginRequest
from app.schemas.user import UserCreate


class AuthService:
    def __init__(self, db: Session):
        self.users = UserRepository(db)

    def register(self, data: UserCreate) -> dict:
        # 1. The email must not be used already.
        if self.users.get_by_email(data.email) is not None:
            raise ConflictException("A user with this email already exists")

        # 2. Save the new user, with the hashed password.
        user = User(
            name=data.name,
            email=data.email,
            password_hash=hash_password(data.password),
            role=self.choose_role(data.email),
        )
        self.users.create(user)

        # 3. Log the user in directly by giving them a token.
        return {"access_token": create_access_token(user.id), "user": user}

    def login(self, data: LoginRequest) -> dict:
        user = self.users.get_by_email(data.email)

        # The same message for a wrong email and a wrong password, so that a
        # stranger can not find out which emails are registered.
        if user is None or not verify_password(data.password, user.password_hash):
            raise UnauthorizedException("Invalid email or password")

        return {"access_token": create_access_token(user.id), "user": user}

    def choose_role(self, email: str) -> UserRole:
        """Decide which role a new user gets."""
        super_admin_email = settings.SUPER_ADMIN_EMAIL.strip().lower()
        if super_admin_email and email.lower() == super_admin_email:
            return UserRole.SUPER_ADMIN

        # The very first user becomes admin, so somebody can create projects.
        if self.users.count() == 0:
            return UserRole.ADMIN

        return UserRole.MEMBER
