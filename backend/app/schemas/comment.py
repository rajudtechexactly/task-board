from datetime import datetime

from pydantic import BaseModel, Field

from app.schemas.common import OutSchema, Page
from app.schemas.user import UserBrief


class CommentCreate(BaseModel):
    comment: str = Field(min_length=1, max_length=5000)


class CommentUpdate(BaseModel):
    comment: str = Field(min_length=1, max_length=5000)


class CommentOut(OutSchema):
    id: int
    task_id: int
    user_id: int
    comment: str
    user: UserBrief | None = None
    created_at: datetime
    updated_at: datetime


class CommentPage(Page):
    items: list[CommentOut]
