import enum

from sqlalchemy import Column, Enum, Integer, String

from app.database.base import Base, TimestampMixin


# An Enum is a list of allowed values. Any other value is rejected.
class UserRole(str, enum.Enum):
    SUPER_ADMIN = "super_admin"
    ADMIN = "admin"
    MEMBER = "member"


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    # We never store the real password, only a scrambled (hashed) version.
    password_hash = Column(String(255), nullable=False)
    role = Column(
        Enum(UserRole, name="user_role"), default=UserRole.MEMBER, nullable=False
    )
