from typing import List

from fastapi import APIRouter

from app.api.deps import CurrentUser, DbSession, SuperAdminUser
from app.repositories.user import UserRepository
from app.schemas.user import RoleUpdate, UserBrief, UserOut
from app.services.user import UserService

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("", response_model=List[UserBrief], summary="List users (for assignment)")
def list_users(db: DbSession, current_user: CurrentUser) -> List[UserBrief]:
    users = UserRepository(db).list(skip=0, limit=500)
    return [UserBrief.model_validate(u) for u in users]


@router.get(
    "/manage",
    response_model=List[UserOut],
    summary="List all users with roles (super admin only)",
)
def list_users_managed(db: DbSession, current_user: SuperAdminUser) -> List[UserOut]:
    return [UserOut.model_validate(u) for u in UserService(db).list_all()]


@router.put(
    "/{user_id}/role",
    response_model=UserOut,
    summary="Change a user's role (super admin only)",
)
def change_role(
    user_id: int,
    data: RoleUpdate,
    db: DbSession,
    current_user: SuperAdminUser,
) -> UserOut:
    return UserService(db).change_role(user_id, data.role, current_user)
