from typing import List, Optional, Tuple

from sqlalchemy.orm import Session

from app.core.exceptions import (
    BadRequestException,
    ForbiddenException,
    NotFoundException,
)
from app.core.permissions import is_admin
from app.models.task import Task, TaskStatus
from app.models.user import User
from app.repositories.activity_log import ActivityLogRepository
from app.repositories.project import ProjectRepository
from app.repositories.task import TaskRepository
from app.repositories.user import UserRepository
from app.schemas.task import TaskCreate, TaskUpdate

STATUS_LABELS = {
    TaskStatus.TODO: "Todo",
    TaskStatus.IN_PROGRESS: "In Progress",
    TaskStatus.DONE: "Done",
}


class TaskService:
    def __init__(self, db: Session):
        self.db = db
        self.tasks = TaskRepository(db)
        self.projects = ProjectRepository(db)
        self.users = UserRepository(db)
        self.activities = ActivityLogRepository(db)

    def list(
        self,
        page: int,
        size: int,
        project_id: Optional[int] = None,
        status: Optional[TaskStatus] = None,
        assigned_to: Optional[int] = None,
        search: Optional[str] = None,
    ) -> Tuple[List[Task], int]:
        skip = (page - 1) * size
        return self.tasks.list_paginated(
            skip=skip,
            limit=size,
            project_id=project_id,
            status=status,
            assigned_to=assigned_to,
            search=search,
        )

    def get(self, task_id: int) -> Task:
        task = self.tasks.get_with_relations(task_id)
        if not task:
            raise NotFoundException("Task not found")
        return task

    def create(self, data: TaskCreate, current_user: User) -> Task:
        project = self.projects.get(data.project_id)
        if not project:
            raise NotFoundException("Project not found")

        if data.assigned_to is not None and not self.users.get(data.assigned_to):
            raise BadRequestException("Assigned user does not exist")

        status = data.status or TaskStatus.TODO
        position = self.tasks.max_position(data.project_id, status) + 1

        task = Task(
            project_id=data.project_id,
            title=data.title,
            description=data.description,
            status=status,
            priority=data.priority,
            due_date=data.due_date,
            assigned_to=data.assigned_to,
            created_by=current_user.id,
            position=position,
        )
        task = self.tasks.create(task)
        self.activities.log(
            user_id=current_user.id,
            action=f"{current_user.name} created task '{task.title}'",
            project_id=task.project_id,
            task_id=task.id,
        )
        return self.tasks.get_with_relations(task.id)

    def update(self, task_id: int, data: TaskUpdate, current_user: User) -> Task:
        task = self.get(task_id)
        self._ensure_can_edit(task, current_user)

        if data.assigned_to is not None and not self.users.get(data.assigned_to):
            raise BadRequestException("Assigned user does not exist")

        fields = data.model_dump(exclude_unset=True)
        status_changed = "status" in fields and fields["status"] != task.status

        for key, value in fields.items():
            setattr(task, key, value)

        if status_changed:
            task.position = (
                self.tasks.max_position(task.project_id, task.status) + 1
            )

        task = self.tasks.update(task)

        if status_changed:
            self.activities.log(
                user_id=current_user.id,
                action=(
                    f"{current_user.name} moved task '{task.title}' "
                    f"to {STATUS_LABELS.get(task.status, task.status)}"
                ),
                project_id=task.project_id,
                task_id=task.id,
            )
        else:
            self.activities.log(
                user_id=current_user.id,
                action=f"{current_user.name} updated task '{task.title}'",
                project_id=task.project_id,
                task_id=task.id,
            )
        return self.tasks.get_with_relations(task.id)

    def change_status(
        self, task_id: int, status: TaskStatus, current_user: User
    ) -> Task:
        task = self.get(task_id)
        self._ensure_can_edit(task, current_user)
        if task.status != status:
            task.status = status
            task.position = self.tasks.max_position(task.project_id, status) + 1
            task = self.tasks.update(task)
            self.activities.log(
                user_id=current_user.id,
                action=(
                    f"{current_user.name} moved task '{task.title}' "
                    f"to {STATUS_LABELS.get(status, status)}"
                ),
                project_id=task.project_id,
                task_id=task.id,
            )
        return self.tasks.get_with_relations(task.id)

    def move(
        self, task_id: int, status: TaskStatus, position: int, current_user: User
    ) -> Task:
        task = self.get(task_id)
        self._ensure_can_edit(task, current_user)
        status_changed = task.status != status
        task.status = status
        task.position = position
        task = self.tasks.update(task)
        if status_changed:
            self.activities.log(
                user_id=current_user.id,
                action=(
                    f"{current_user.name} moved task '{task.title}' "
                    f"to {STATUS_LABELS.get(status, status)}"
                ),
                project_id=task.project_id,
                task_id=task.id,
            )
        return self.tasks.get_with_relations(task.id)

    def delete(self, task_id: int, current_user: User) -> None:
        task = self.get(task_id)
        self._ensure_can_manage(task, current_user)
        self.tasks.delete(task)

    def _ensure_can_edit(self, task: Task, user: User) -> None:
        # Admins, the creator, or the assignee may edit a task.
        if is_admin(user):
            return
        if task.created_by == user.id or task.assigned_to == user.id:
            return
        raise ForbiddenException("You cannot edit this task")

    def _ensure_can_manage(self, task: Task, user: User) -> None:
        # Only admins or the creator may delete a task.
        if is_admin(user) or task.created_by == user.id:
            return
        raise ForbiddenException("You cannot delete this task")
