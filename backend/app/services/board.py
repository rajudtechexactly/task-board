from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.models.task import TaskStatus
from app.repositories.board import BoardRepository
from app.repositories.project import ProjectRepository
from app.repositories.task import TaskRepository
from app.schemas.board import BoardColumn, BoardOut
from app.schemas.task import TaskOut

# Maps the kanban columns to their underlying task status.
COLUMN_STATUS = {
    "Todo": TaskStatus.TODO,
    "In Progress": TaskStatus.IN_PROGRESS,
    "Done": TaskStatus.DONE,
}


class BoardService:
    def __init__(self, db: Session):
        self.db = db
        self.boards = BoardRepository(db)
        self.projects = ProjectRepository(db)
        self.tasks = TaskRepository(db)

    def get_board(self, project_id: int) -> BoardOut:
        project = self.projects.get(project_id)
        if not project:
            raise NotFoundException("Project not found")

        boards = self.boards.list_by_project(project_id)
        if not boards:
            boards = self.boards.create_default_boards(project_id)

        tasks = self.tasks.list_by_project(project_id)
        tasks_by_status: dict[TaskStatus, list] = {
            TaskStatus.TODO: [],
            TaskStatus.IN_PROGRESS: [],
            TaskStatus.DONE: [],
        }
        for task in tasks:
            tasks_by_status.setdefault(task.status, []).append(task)

        columns = []
        for board in boards:
            status = COLUMN_STATUS.get(board.name, TaskStatus.TODO)
            column_tasks = sorted(
                tasks_by_status.get(status, []), key=lambda t: t.position
            )
            columns.append(
                BoardColumn(
                    id=board.id,
                    name=board.name,
                    status=status.value,
                    position=board.position,
                    tasks=[TaskOut.model_validate(t) for t in column_tasks],
                )
            )

        return BoardOut(
            project_id=project.id,
            project_name=project.name,
            columns=columns,
        )
