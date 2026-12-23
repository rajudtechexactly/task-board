from sqlalchemy import func, or_

from app.models.task import Task, TaskStatus
from app.repositories.base import BaseRepository
from app.utils.pagination import paginate


class TaskRepository(BaseRepository):
    model = Task

    def list(
        self,
        page: int,
        size: int,
        project_id: int | None,
        status: TaskStatus | None,
        assigned_to: int | None,
        search: str | None,
    ) -> dict:
        # Start with all tasks, then add only the filters the user asked for.
        query = self.db.query(Task)
        if project_id is not None:
            query = query.filter(Task.project_id == project_id)
        if status is not None:
            query = query.filter(Task.status == status)
        if assigned_to is not None:
            query = query.filter(Task.assigned_to == assigned_to)
        if search:
            pattern = f"%{search}%"
            query = query.filter(
                or_(Task.title.ilike(pattern), Task.description.ilike(pattern))
            )

        query = query.order_by(Task.position, Task.created_at.desc())
        return paginate(query, page, size)

    def list_by_project(self, project_id: int) -> list[Task]:
        """All tasks of one project, used to build the kanban board."""
        return (
            self.db.query(Task)
            .filter(Task.project_id == project_id)
            .order_by(Task.position, Task.created_at.desc())
            .all()
        )

    def next_position(self, project_id: int, status: TaskStatus) -> int:
        """The position at the bottom of a board column."""
        last_position = (
            self.db.query(func.max(Task.position))
            .filter(Task.project_id == project_id, Task.status == status)
            .scalar()  # gives one single value instead of a list of rows
        )
        if last_position is None:  # the column is empty
            return 0
        return last_position + 1
