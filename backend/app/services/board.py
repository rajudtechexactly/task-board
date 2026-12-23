from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.models.task import TaskStatus
from app.repositories.board import BoardRepository
from app.repositories.project import ProjectRepository
from app.repositories.task import TaskRepository

# Which task status belongs to which column name.
COLUMN_STATUS = {
    "Todo": TaskStatus.TODO,
    "In Progress": TaskStatus.IN_PROGRESS,
    "Done": TaskStatus.DONE,
}


class BoardService:
    def __init__(self, db: Session):
        self.boards = BoardRepository(db)
        self.projects = ProjectRepository(db)
        self.tasks = TaskRepository(db)

    def get_board(self, project_id: int) -> dict:
        project = self.projects.get(project_id)
        if project is None:
            raise NotFoundException("Project not found")

        boards = self.boards.list_by_project(project_id)
        if not boards:  # a project without columns: create them now
            self.boards.create_default_boards(project_id)
            boards = self.boards.list_by_project(project_id)

        all_tasks = self.tasks.list_by_project(project_id)

        # Put every task into the column that matches its status.
        columns = []
        for board in boards:
            status = COLUMN_STATUS.get(board.name, TaskStatus.TODO)

            column_tasks = []
            for task in all_tasks:
                if task.status == status:
                    column_tasks.append(task)

            columns.append(
                {
                    "id": board.id,
                    "name": board.name,
                    "status": status,
                    "position": board.position,
                    "tasks": column_tasks,
                }
            )

        return {
            "project_id": project.id,
            "project_name": project.name,
            "columns": columns,
        }
