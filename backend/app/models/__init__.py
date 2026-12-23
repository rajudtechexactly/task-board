"""Database tables. One class = one table. One object = one row.

Words you will see again and again in this folder:
    primary_key=True      the unique id of each row
    index=True            makes searching by this column faster
    nullable=False        the column can not be empty
    ForeignKey            this column holds the id of a row in another table
    ondelete="CASCADE"    if the parent row is deleted, delete this row too
    ondelete="SET NULL"   if the parent row is deleted, make this column empty
    relationship          lets us write task.creator.name instead of
                          searching for the user ourselves
    lazy="joined"         load the related user together with the row,
                          in the same database query

All models are imported here, so SQLAlchemy and Alembic know every table.
"""
from app.models.activity_log import ActivityLog
from app.models.board import Board
from app.models.comment import Comment
from app.models.project import Project
from app.models.task import Task, TaskPriority, TaskStatus
from app.models.user import User, UserRole
