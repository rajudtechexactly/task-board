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
from app.schemas.task import TaskCreate, TaskMove, TaskUpdate

# Nice names of the statuses for the activity log.
STATUS_LABELS = {
    TaskStatus.TODO: "Todo",
    TaskStatus.IN_PROGRESS: "In Progress",
    TaskStatus.DONE: "Done",
}


class TaskService:
    def __init__(self, db: Session):
        self.tasks = TaskRepository(db)
        self.projects = ProjectRepository(db)
        self.users = UserRepository(db)
        self.activities = ActivityLogRepository(db)

    # ---------- What the routes call ----------

    def list(
        self,
        page: int,
        size: int,
        project_id: int | None,
        status: TaskStatus | None,
        assigned_to: int | None,
        search: str | None,
    ) -> dict:
        return self.tasks.list(page, size, project_id, status, assigned_to, search)

    def get(self, task_id: int) -> Task:
        task = self.tasks.get(task_id)
        if task is None:
            raise NotFoundException("Task not found")
        return task

    def create(self, data: TaskCreate, current_user: User) -> Task:
        if self.projects.get(data.project_id) is None:
            raise NotFoundException("Project not found")
        self.check_assigned_user_exists(data.assigned_to)

        task = Task(
            project_id=data.project_id,
            title=data.title,
            description=data.description,
            status=data.status,
            priority=data.priority,
            due_date=data.due_date,
            assigned_to=data.assigned_to,
            created_by=current_user.id,
            position=self.tasks.next_position(data.project_id, data.status),
        )
        self.tasks.create(task)

        self.save_history(task, current_user, f"created task '{task.title}'")
        return task

    def update(self, task_id: int, data: TaskUpdate, current_user: User) -> Task:
        task = self.get(task_id)
        self.check_can_edit(task, current_user)
        self.check_assigned_user_exists(data.assigned_to)

        # exclude_unset=True keeps only the fields the user really sent.
        # Example: {"title": "New title"} -> the other fields are not touched.
        changes = data.model_dump(exclude_unset=True)

        status_changed = "status" in changes and changes["status"] != task.status
        if status_changed:
            # The task goes to the bottom of its new column.
            task.position = self.tasks.next_position(
                task.project_id, changes["status"]
            )

        # setattr(task, "title", "New") is the same as task.title = "New"
        for field, value in changes.items():
            setattr(task, field, value)
        self.tasks.update(task)

        if status_changed:
            self.save_move_history(task, current_user)
        else:
            self.save_history(task, current_user, f"updated task '{task.title}'")
        return task

    def change_status(
        self, task_id: int, new_status: TaskStatus, current_user: User
    ) -> Task:
        task = self.get(task_id)
        self.check_can_edit(task, current_user)

        if task.status == new_status:
            return task  # nothing to change

        task.position = self.tasks.next_position(task.project_id, new_status)
        task.status = new_status
        self.tasks.update(task)

        self.save_move_history(task, current_user)
        return task

    def move(self, data: TaskMove, current_user: User) -> Task:
        """Called when the user drops a card somewhere on the board."""
        task = self.get(data.task_id)
        self.check_can_edit(task, current_user)

        status_changed = task.status != data.status
        task.status = data.status
        task.position = data.position
        self.tasks.update(task)

        # Moving a card up or down in the same column is not worth a history line.
        if status_changed:
            self.save_move_history(task, current_user)
        return task

    def delete(self, task_id: int, current_user: User) -> None:
        task = self.get(task_id)
        self.check_can_delete(task, current_user)
        self.tasks.delete(task)

    # ---------- Checks used by the functions above ----------

    def check_can_edit(self, task: Task, user: User) -> None:
        """Admins, the creator and the assigned person may edit a task."""
        if is_admin(user):
            return
        if task.created_by == user.id or task.assigned_to == user.id:
            return
        raise ForbiddenException("You cannot edit this task")

    def check_can_delete(self, task: Task, user: User) -> None:
        """Only admins and the creator may delete a task."""
        if is_admin(user) or task.created_by == user.id:
            return
        raise ForbiddenException("You cannot delete this task")

    def check_assigned_user_exists(self, user_id: int | None) -> None:
        """A task can have no assigned user, but it can not have a fake one."""
        if user_id is not None and self.users.get(user_id) is None:
            raise BadRequestException("Assigned user does not exist")

    # ---------- History ----------

    def save_history(self, task: Task, user: User, text: str) -> None:
        self.activities.log(
            user_id=user.id,
            action=f"{user.name} {text}",
            project_id=task.project_id,
            task_id=task.id,
        )

    def save_move_history(self, task: Task, user: User) -> None:
        label = STATUS_LABELS[task.status]
        self.save_history(task, user, f"moved task '{task.title}' to {label}")
