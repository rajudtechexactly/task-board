from typing import List, Optional, Tuple

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, joinedload

from app.models.project import Project
from app.models.task import Task
from app.repositories.base import BaseRepository


class ProjectRepository(BaseRepository[Project]):
    def __init__(self, db: Session):
        super().__init__(Project, db)

    def get_with_creator(self, id: int) -> Optional[Project]:
        stmt = (
            select(Project)
            .options(joinedload(Project.creator))
            .where(Project.id == id)
        )
        return self.db.scalars(stmt).first()

    def list_paginated(
        self, skip: int = 0, limit: int = 20, search: Optional[str] = None
    ) -> Tuple[List[Project], int]:
        stmt = select(Project).options(joinedload(Project.creator))
        count_stmt = select(func.count()).select_from(Project)

        if search:
            pattern = f"%{search}%"
            condition = or_(
                Project.name.ilike(pattern), Project.description.ilike(pattern)
            )
            stmt = stmt.where(condition)
            count_stmt = count_stmt.where(condition)

        total = self.db.scalar(count_stmt) or 0
        stmt = stmt.order_by(Project.created_at.desc()).offset(skip).limit(limit)
        items = list(self.db.scalars(stmt).all())
        return items, total

    def task_count(self, project_id: int) -> int:
        return (
            self.db.scalar(
                select(func.count())
                .select_from(Task)
                .where(Task.project_id == project_id)
            )
            or 0
        )
