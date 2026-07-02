import enum
from typing import List

from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, TimestampMixin


class UserRole(str, enum.Enum):
    SUPER_ADMIN = "super_admin"
    ADMIN = "admin"
    MEMBER = "member"


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(
        String(255), unique=True, index=True, nullable=False
    )
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole, name="user_role"), default=UserRole.MEMBER, nullable=False
    )

    projects: Mapped[List["Project"]] = relationship(
        back_populates="creator", cascade="all, delete-orphan"
    )
    created_tasks: Mapped[List["Task"]] = relationship(
        back_populates="creator", foreign_keys="Task.created_by"
    )
    assigned_tasks: Mapped[List["Task"]] = relationship(
        back_populates="assignee", foreign_keys="Task.assigned_to"
    )
    comments: Mapped[List["Comment"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
    activities: Mapped[List["ActivityLog"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
