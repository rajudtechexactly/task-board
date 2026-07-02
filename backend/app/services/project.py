from typing import List, Tuple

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
        self.db = db
        self.projects = ProjectRepository(db)
        self.boards = BoardRepository(db)
        self.activities = ActivityLogRepository(db)

    def list(
        self, page: int, size: int, search: str | None = None
    ) -> Tuple[List[Project], int]:
        skip = (page - 1) * size
        return self.projects.list_paginated(skip=skip, limit=size, search=search)

    def get(self, project_id: int) -> Project:
        project = self.projects.get_with_creator(project_id)
        if not project:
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
        project = self.projects.create(project)
        self.boards.create_default_boards(project.id)
        self.activities.log(
            user_id=current_user.id,
            action=f"{current_user.name} created project '{project.name}'",
            project_id=project.id,
        )
        return self.projects.get_with_creator(project.id)

    def update(
        self, project_id: int, data: ProjectUpdate, current_user: User
    ) -> Project:
        project = self.get(project_id)
        self._ensure_can_manage(project, current_user)

        if data.name is not None:
            project.name = data.name
        if data.description is not None:
            project.description = data.description
        project = self.projects.update(project)
        self.activities.log(
            user_id=current_user.id,
            action=f"{current_user.name} updated project '{project.name}'",
            project_id=project.id,
        )
        return self.projects.get_with_creator(project.id)

    def delete(self, project_id: int, current_user: User) -> None:
        project = self.get(project_id)
        self._ensure_can_manage(project, current_user)
        self.projects.delete(project)

    def _ensure_can_manage(self, project: Project, user: User) -> None:
        if not is_admin(user) and project.created_by != user.id:
            raise ForbiddenException(
                "You do not have permission to manage this project"
            )
