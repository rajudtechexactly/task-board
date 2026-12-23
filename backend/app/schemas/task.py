from datetime import datetime

from pydantic import BaseModel, Field

from app.models.task import TaskPriority, TaskStatus
from app.schemas.common import OutSchema, Page
from app.schemas.user import UserBrief


class TaskCreate(BaseModel):
    project_id: int
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(None, max_length=10000)
    priority: TaskPriority = TaskPriority.MEDIUM
    due_date: datetime | None = None
    assigned_to: int | None = None
    status: TaskStatus = TaskStatus.TODO


class TaskUpdate(BaseModel):
    # Everything is optional: the user sends only what they want to change.

    # These may be left out, but they can not be empty. There is no "| None"
    # in the type, so sending null gives error 422.
    title: str = Field(None, min_length=1, max_length=255)
    priority: TaskPriority = None
    status: TaskStatus = None

    # These may be empty: sending null clears them.
    description: str | None = Field(None, max_length=10000)
    due_date: datetime | None = None
    assigned_to: int | None = None


class TaskStatusUpdate(BaseModel):
    status: TaskStatus


class TaskMove(BaseModel):
    """Sent when a card is dropped somewhere on the board."""

    task_id: int
    status: TaskStatus
    position: int = 0


class TaskOut(OutSchema):
    id: int
    project_id: int
    title: str
    description: str | None = None
    status: TaskStatus
    priority: TaskPriority
    due_date: datetime | None = None
    assigned_to: int | None = None
    created_by: int
    position: int
    assignee: UserBrief | None = None
    creator: UserBrief | None = None
    created_at: datetime
    updated_at: datetime


class TaskPage(Page):
    items: list[TaskOut]
