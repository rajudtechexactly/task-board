from fastapi import APIRouter

from app.api.deps import CurrentUser, DbSession
from app.schemas.task import TaskMove, TaskOut
from app.services.task import TaskService

router = APIRouter(prefix="/board", tags=["Board"])


@router.put("/task/move", response_model=TaskOut, summary="Move a task on the board")
def move_task(
    data: TaskMove, db: DbSession, current_user: CurrentUser
) -> TaskOut:
    return TaskService(db).move(
        data.task_id, data.status, data.position, current_user
    )
