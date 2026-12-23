from sqlalchemy.orm import Session

from app.core.exceptions import BadRequestException, NotFoundException
from app.models.user import User, UserRole
from app.repositories.user import UserRepository


class UserService:
    def __init__(self, db: Session):
        self.users = UserRepository(db)

    def list_all(self) -> list[User]:
        return self.users.list_all()

    def change_role(
        self, user_id: int, new_role: UserRole, current_user: User
    ) -> User:
        # Only a super admin can get here (the route checks it). Because they
        # can not change their own role, one super admin is always left.
        if user_id == current_user.id:
            raise BadRequestException("You cannot change your own role")

        user = self.users.get(user_id)
        if user is None:
            raise NotFoundException("User not found")

        user.role = new_role
        return self.users.update(user)
