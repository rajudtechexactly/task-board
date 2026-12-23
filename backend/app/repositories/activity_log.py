from app.models.activity_log import ActivityLog
from app.repositories.base import BaseRepository
from app.utils.pagination import paginate


class ActivityLogRepository(BaseRepository):
    model = ActivityLog

    def log(
        self, user_id: int, action: str, project_id: int, task_id: int | None = None
    ) -> None:
        """Write one line of history."""
        self.create(
            ActivityLog(
                user_id=user_id,
                action=action,
                project_id=project_id,
                task_id=task_id,
            )
        )

    def list_by_project(self, project_id: int, page: int, size: int) -> dict:
        query = (
            self.db.query(ActivityLog)
            .filter(ActivityLog.project_id == project_id)
            .order_by(ActivityLog.created_at.desc())  # newest first
        )
        return paginate(query, page, size)
