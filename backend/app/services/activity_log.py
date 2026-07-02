from typing import List, Tuple

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.models.activity_log import ActivityLog
from app.repositories.activity_log import ActivityLogRepository
from app.repositories.project import ProjectRepository


class ActivityLogService:
    def __init__(self, db: Session):
        self.db = db
        self.activities = ActivityLogRepository(db)
        self.projects = ProjectRepository(db)

    def list_by_project(
        self, project_id: int, page: int, size: int
    ) -> Tuple[List[ActivityLog], int]:
        if not self.projects.get(project_id):
            raise NotFoundException("Project not found")
        skip = (page - 1) * size
        return self.activities.list_by_project(project_id, skip=skip, limit=size)
