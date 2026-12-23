from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db, require_super_admin
from app.models.user import User
from app.schemas.user import RoleUpdate, UserBrief, UserOut
from app.services.user import UserService

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("", response_model=list[UserBrief])
def list_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Used by the frontend to choose who a task is assigned to."""
    return UserService(db).list_all()


@router.get("/manage", response_model=list[UserOut])
def list_users_with_roles(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_super_admin),
):
    """Super admin only."""
    return UserService(db).list_all()


@router.put("/{user_id}/role", response_model=UserOut)
def change_role(
    user_id: int,
    data: RoleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_super_admin),
):
    """Super admin only."""
    return UserService(db).change_role(user_id, data.role, current_user)
