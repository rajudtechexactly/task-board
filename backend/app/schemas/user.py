from datetime import datetime

from pydantic import BaseModel, EmailStr, Field

from app.models.user import UserRole
from app.schemas.common import OutSchema


class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)


class RoleUpdate(BaseModel):
    role: UserRole


class UserOut(OutSchema):
    # There is no password_hash here, so it can never be sent to the browser.
    id: int
    name: str
    email: EmailStr
    role: UserRole
    created_at: datetime
    updated_at: datetime


class UserBrief(OutSchema):
    """A small version of a user, shown inside tasks, comments and so on."""

    id: int
    name: str
    email: EmailStr
