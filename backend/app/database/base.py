"""The parent classes of all our tables."""
from sqlalchemy import Column, DateTime, func
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Every table class inherits from Base. This is how SQLAlchemy finds them."""


class TimestampMixin:
    """Adds two columns to a table: created_at and updated_at.

    A "mixin" is a small class with extra things that other classes can add.
    We write the columns once here instead of repeating them in every table.
    func.now() means: the database fills in the current time by itself.
    """

    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
