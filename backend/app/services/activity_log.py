from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.repositories.activity_log import ActivityLogRepository
from app.repositories.project import ProjectRepository


class ActivityLogService:
    def __init__(self, db: Session):
        self.activities = ActivityLogRepository(db)
        self.projects = ProjectRepository(db)

    def list_by_project(self, project_id: int, page: int, size: int) -> dict:
        if self.projects.get(project_id) is None:
            raise NotFoundException("Project not found")
        return self.activities.list_by_project(project_id, page, size)
