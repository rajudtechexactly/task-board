from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.task import TaskMove, TaskOut
from app.services.task import TaskService

router = APIRouter(prefix="/board", tags=["Board"])


@router.put("/task/move", response_model=TaskOut)
def move_task(
    data: TaskMove,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return TaskService(db).move(data, current_user)
