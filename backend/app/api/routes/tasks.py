from math import ceil

from fastapi import APIRouter, Query, status

from app.api.deps import CurrentUser, DbSession
from app.models.task import TaskStatus
from app.schemas.comment import CommentCreate, CommentOut
from app.schemas.common import Message, PaginatedResponse
from app.schemas.task import (
    TaskCreate,
    TaskOut,
    TaskStatusUpdate,
    TaskUpdate,
)
from app.services.comment import CommentService
from app.services.task import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("", response_model=PaginatedResponse[TaskOut], summary="List tasks")
def list_tasks(
    db: DbSession,
    current_user: CurrentUser,
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    project_id: int | None = Query(None),
    status: TaskStatus | None = Query(None),
    assigned_to: int | None = Query(None),
    search: str | None = Query(None),
) -> PaginatedResponse[TaskOut]:
    items, total = TaskService(db).list(
        page, size, project_id, status, assigned_to, search
    )
    return PaginatedResponse[TaskOut](
        items=[TaskOut.model_validate(t) for t in items],
        total=total,
        page=page,
        size=size,
        pages=ceil(total / size) if total else 0,
    )


@router.post(
    "",
    response_model=TaskOut,
    status_code=status.HTTP_201_CREATED,
    summary="Create a task",
)
def create_task(
    data: TaskCreate, db: DbSession, current_user: CurrentUser
) -> TaskOut:
    return TaskService(db).create(data, current_user)


@router.get("/{task_id}", response_model=TaskOut, summary="Get a task")
def get_task(task_id: int, db: DbSession, current_user: CurrentUser) -> TaskOut:
    return TaskService(db).get(task_id)


@router.put("/{task_id}", response_model=TaskOut, summary="Update a task")
def update_task(
    task_id: int, data: TaskUpdate, db: DbSession, current_user: CurrentUser
) -> TaskOut:
    return TaskService(db).update(task_id, data, current_user)


@router.delete("/{task_id}", response_model=Message, summary="Delete a task")
def delete_task(
    task_id: int, db: DbSession, current_user: CurrentUser
) -> Message:
    TaskService(db).delete(task_id, current_user)
    return Message(detail="Task deleted successfully")


@router.put(
    "/{task_id}/status", response_model=TaskOut, summary="Change task status"
)
def change_status(
    task_id: int,
    data: TaskStatusUpdate,
    db: DbSession,
    current_user: CurrentUser,
) -> TaskOut:
    return TaskService(db).change_status(task_id, data.status, current_user)


# ---- Comments nested under tasks ----


@router.get(
    "/{task_id}/comments",
    response_model=PaginatedResponse[CommentOut],
    summary="List comments for a task",
)
def list_comments(
    task_id: int,
    db: DbSession,
    current_user: CurrentUser,
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
) -> PaginatedResponse[CommentOut]:
    items, total = CommentService(db).list(task_id, page, size)
    return PaginatedResponse[CommentOut](
        items=[CommentOut.model_validate(c) for c in items],
        total=total,
        page=page,
        size=size,
        pages=ceil(total / size) if total else 0,
    )


@router.post(
    "/{task_id}/comments",
    response_model=CommentOut,
    status_code=status.HTTP_201_CREATED,
    summary="Add a comment to a task",
)
def add_comment(
    task_id: int,
    data: CommentCreate,
    db: DbSession,
    current_user: CurrentUser,
) -> CommentOut:
    return CommentService(db).create(task_id, data, current_user)
