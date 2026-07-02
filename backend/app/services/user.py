from typing import List

from sqlalchemy.orm import Session

from app.core.exceptions import BadRequestException, NotFoundException
from app.models.user import User, UserRole
from app.repositories.user import UserRepository


class UserService:
    def __init__(self, db: Session):
        self.db = db
        self.users = UserRepository(db)

    def list_all(self) -> List[User]:
        return self.users.list(skip=0, limit=500)

    def change_role(
        self, user_id: int, new_role: UserRole, current_user: User
    ) -> User:
        if user_id == current_user.id:
            raise BadRequestException("You cannot change your own role")

        user = self.users.get(user_id)
        if not user:
            raise NotFoundException("User not found")

        if user.role == new_role:
            return user

        # Guard against removing the last super admin in the system.
        if user.role == UserRole.SUPER_ADMIN and new_role != UserRole.SUPER_ADMIN:
            remaining = sum(
                1
                for u in self.users.list(skip=0, limit=1000)
                if u.role == UserRole.SUPER_ADMIN and u.id != user.id
            )
            if remaining == 0:
                raise BadRequestException(
                    "Cannot demote the last super admin"
                )

        user.role = new_role
        return self.users.update(user)
