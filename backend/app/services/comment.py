from sqlalchemy.orm import Session

from app.core.exceptions import ForbiddenException, NotFoundException
from app.core.permissions import is_admin
from app.models.comment import Comment
from app.models.user import User
from app.repositories.activity_log import ActivityLogRepository
from app.repositories.comment import CommentRepository
from app.repositories.task import TaskRepository
from app.schemas.comment import CommentCreate, CommentUpdate


class CommentService:
    def __init__(self, db: Session):
        self.comments = CommentRepository(db)
        self.tasks = TaskRepository(db)
        self.activities = ActivityLogRepository(db)

    def list(self, task_id: int, page: int, size: int) -> dict:
        if self.tasks.get(task_id) is None:
            raise NotFoundException("Task not found")
        return self.comments.list_by_task(task_id, page, size)

    def get(self, comment_id: int) -> Comment:
        comment = self.comments.get(comment_id)
        if comment is None:
            raise NotFoundException("Comment not found")
        return comment

    def create(
        self, task_id: int, data: CommentCreate, current_user: User
    ) -> Comment:
        task = self.tasks.get(task_id)
        if task is None:
            raise NotFoundException("Task not found")

        comment = Comment(
            task_id=task.id,
            user_id=current_user.id,
            comment=data.comment,
        )
        self.comments.create(comment)

        self.activities.log(
            user_id=current_user.id,
            action=f"{current_user.name} added a comment on '{task.title}'",
            project_id=task.project_id,
            task_id=task.id,
        )
        return comment

    def update(
        self, comment_id: int, data: CommentUpdate, current_user: User
    ) -> Comment:
        comment = self.get(comment_id)
        if comment.user_id != current_user.id and not is_admin(current_user):
            raise ForbiddenException("You can only edit your own comments")

        comment.comment = data.comment
        return self.comments.update(comment)

    def delete(self, comment_id: int, current_user: User) -> None:
        comment = self.get(comment_id)
        if comment.user_id != current_user.id and not is_admin(current_user):
            raise ForbiddenException("You can only delete your own comments")

        self.comments.delete(comment)
