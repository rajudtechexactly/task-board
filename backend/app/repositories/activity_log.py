from typing import List, Optional, Tuple

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload

from app.models.activity_log import ActivityLog
from app.repositories.base import BaseRepository


class ActivityLogRepository(BaseRepository[ActivityLog]):
    def __init__(self, db: Session):
        super().__init__(ActivityLog, db)

    def log(
        self,
        user_id: int,
        action: str,
        project_id: Optional[int] = None,
        task_id: Optional[int] = None,
    ) -> ActivityLog:
        entry = ActivityLog(
            user_id=user_id,
            action=action,
            project_id=project_id,
            task_id=task_id,
        )
        self.db.add(entry)
        self.db.commit()
        self.db.refresh(entry)
        return entry

    def list_by_project(
        self, project_id: int, skip: int = 0, limit: int = 20
    ) -> Tuple[List[ActivityLog], int]:
        total = (
            self.db.scalar(
                select(func.count())
                .select_from(ActivityLog)
                .where(ActivityLog.project_id == project_id)
            )
            or 0
        )
        stmt = (
            select(ActivityLog)
            .options(joinedload(ActivityLog.user))
            .where(ActivityLog.project_id == project_id)
            .order_by(ActivityLog.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        items = list(self.db.scalars(stmt).all())
        return items, total
