from datetime import datetime

from pydantic import BaseModel, Field

from app.schemas.common import OutSchema, Page
from app.schemas.user import UserBrief


class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    description: str | None = Field(None, max_length=5000)


class ProjectUpdate(BaseModel):
    # Everything is optional: the user sends only what they want to change.
    name: str | None = Field(None, min_length=1, max_length=255)
    description: str | None = Field(None, max_length=5000)


class ProjectOut(OutSchema):
    id: int
    name: str
    description: str | None = None
    created_by: int
    creator: UserBrief | None = None
    created_at: datetime
    updated_at: datetime


class ProjectPage(Page):
    items: list[ProjectOut]
