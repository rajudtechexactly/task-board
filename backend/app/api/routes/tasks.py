from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.task import TaskStatus
from app.models.user import User
from app.schemas.comment import CommentCreate, CommentOut, CommentPage
from app.schemas.common import Message
from app.schemas.task import (
    TaskCreate,
    TaskOut,
    TaskPage,
    TaskStatusUpdate,
    TaskUpdate,
)
from app.services.comment import CommentService
from app.services.task import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("", response_model=TaskPage)
def list_tasks(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    project_id: int | None = None,
    status: TaskStatus | None = None,
    assigned_to: int | None = None,
    search: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return TaskService(db).list(page, size, project_id, status, assigned_to, search)


@router.post("", response_model=TaskOut, status_code=201)
def create_task(
    data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return TaskService(db).create(data, current_user)


@router.get("/{task_id}", response_model=TaskOut)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return TaskService(db).get(task_id)


@router.put("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int,
    data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return TaskService(db).update(task_id, data, current_user)


@router.delete("/{task_id}", response_model=Message)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    TaskService(db).delete(task_id, current_user)
    return {"detail": "Task deleted successfully"}


@router.put("/{task_id}/status", response_model=TaskOut)
def change_status(
    task_id: int,
    data: TaskStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return TaskService(db).change_status(task_id, data.status, current_user)


# ---------- Comments of a task ----------


@router.get("/{task_id}/comments", response_model=CommentPage)
def list_comments(
    task_id: int,
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return CommentService(db).list(task_id, page, size)


@router.post("/{task_id}/comments", response_model=CommentOut, status_code=201)
def add_comment(
    task_id: int,
    data: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return CommentService(db).create(task_id, data, current_user)
