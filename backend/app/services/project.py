from sqlalchemy.orm import Session

from app.core.exceptions import ForbiddenException, NotFoundException
from app.core.permissions import is_admin
from app.models.project import Project
from app.models.user import User
from app.repositories.activity_log import ActivityLogRepository
from app.repositories.board import BoardRepository
from app.repositories.project import ProjectRepository
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectService:
    def __init__(self, db: Session):
        self.projects = ProjectRepository(db)
        self.boards = BoardRepository(db)
        self.activities = ActivityLogRepository(db)

    def list(self, page: int, size: int, search: str | None) -> dict:
        return self.projects.list(page, size, search)

    def get(self, project_id: int) -> Project:
        project = self.projects.get(project_id)
        if project is None:
            raise NotFoundException("Project not found")
        return project

    def create(self, data: ProjectCreate, current_user: User) -> Project:
        if not is_admin(current_user):
            raise ForbiddenException("Only admins can create projects")

        project = Project(
            name=data.name,
            description=data.description,
            created_by=current_user.id,
        )
        self.projects.create(project)
        self.boards.create_default_boards(project.id)

        self.activities.log(
            user_id=current_user.id,
            action=f"{current_user.name} created project '{project.name}'",
            project_id=project.id,
        )
        return project

    def update(
        self, project_id: int, data: ProjectUpdate, current_user: User
    ) -> Project:
        project = self.get(project_id)
        self.check_can_manage(project, current_user)

        if data.name is not None:
            project.name = data.name
        if data.description is not None:
            project.description = data.description
        self.projects.update(project)

        self.activities.log(
            user_id=current_user.id,
            action=f"{current_user.name} updated project '{project.name}'",
            project_id=project.id,
        )
        return project

    def delete(self, project_id: int, current_user: User) -> None:
        project = self.get(project_id)
        self.check_can_manage(project, current_user)

        # PostgreSQL also deletes the boards, tasks, comments and history of
        # this project, because of ondelete="CASCADE" in the models.
        self.projects.delete(project)

    def check_can_manage(self, project: Project, user: User) -> None:
        """Admins and the creator may update or delete a project."""
        if is_admin(user) or project.created_by == user.id:
            return
        raise ForbiddenException("You do not have permission to manage this project")
