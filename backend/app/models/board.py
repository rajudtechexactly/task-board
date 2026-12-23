from sqlalchemy import Column, ForeignKey, Integer, String

from app.database.base import Base


class Board(Base):
    """One column of the kanban board: Todo, In Progress or Done."""

    __tablename__ = "boards"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(
        Integer,
        ForeignKey("projects.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    name = Column(String(100), nullable=False)
    # Order of the columns. 0 = the first one on the left.
    position = Column(Integer, default=0, nullable=False)
