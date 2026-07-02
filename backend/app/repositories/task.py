from typing import List, Optional, Tuple

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, joinedload

from app.models.task import Task, TaskStatus
from app.repositories.base import BaseRepository


class TaskRepository(BaseRepository[Task]):
    def __init__(self, db: Session):
        super().__init__(Task, db)

    def get_with_relations(self, id: int) -> Optional[Task]:
        stmt = (
            select(Task)
            .options(joinedload(Task.assignee), joinedload(Task.creator))
            .where(Task.id == id)
        )
        return self.db.scalars(stmt).first()

    def list_paginated(
        self,
        skip: int = 0,
        limit: int = 20,
        project_id: Optional[int] = None,
        status: Optional[TaskStatus] = None,
        assigned_to: Optional[int] = None,
        search: Optional[str] = None,
    ) -> Tuple[List[Task], int]:
        stmt = select(Task).options(
            joinedload(Task.assignee), joinedload(Task.creator)
        )
        count_stmt = select(func.count()).select_from(Task)

        conditions = []
        if project_id is not None:
            conditions.append(Task.project_id == project_id)
        if status is not None:
            conditions.append(Task.status == status)
        if assigned_to is not None:
            conditions.append(Task.assigned_to == assigned_to)
        if search:
            pattern = f"%{search}%"
            conditions.append(
                or_(Task.title.ilike(pattern), Task.description.ilike(pattern))
            )

        for cond in conditions:
            stmt = stmt.where(cond)
            count_stmt = count_stmt.where(cond)

        total = self.db.scalar(count_stmt) or 0
        stmt = (
            stmt.order_by(Task.position, Task.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        items = list(self.db.scalars(stmt).all())
        return items, total

    def list_by_project(self, project_id: int) -> List[Task]:
        stmt = (
            select(Task)
            .options(joinedload(Task.assignee), joinedload(Task.creator))
            .where(Task.project_id == project_id)
            .order_by(Task.position, Task.created_at.desc())
        )
        return list(self.db.scalars(stmt).all())

    def max_position(self, project_id: int, status: TaskStatus) -> int:
        result = self.db.scalar(
            select(func.max(Task.position)).where(
                Task.project_id == project_id, Task.status == status
            )
        )
        return result if result is not None else -1
