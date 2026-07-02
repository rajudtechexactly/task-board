from typing import List, Tuple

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
        self.db = db
        self.comments = CommentRepository(db)
        self.tasks = TaskRepository(db)
        self.activities = ActivityLogRepository(db)

    def list(
        self, task_id: int, page: int, size: int
    ) -> Tuple[List[Comment], int]:
        if not self.tasks.get(task_id):
            raise NotFoundException("Task not found")
        skip = (page - 1) * size
        return self.comments.list_by_task(task_id, skip=skip, limit=size)

    def create(
        self, task_id: int, data: CommentCreate, current_user: User
    ) -> Comment:
        task = self.tasks.get(task_id)
        if not task:
            raise NotFoundException("Task not found")
        comment = Comment(
            task_id=task_id,
            user_id=current_user.id,
            comment=data.comment,
        )
        comment = self.comments.create(comment)
        self.activities.log(
            user_id=current_user.id,
            action=f"{current_user.name} added a comment on '{task.title}'",
            project_id=task.project_id,
            task_id=task.id,
        )
        return self.comments.get_with_user(comment.id)

    def update(
        self, comment_id: int, data: CommentUpdate, current_user: User
    ) -> Comment:
        comment = self.comments.get(comment_id)
        if not comment:
            raise NotFoundException("Comment not found")
        if comment.user_id != current_user.id and not is_admin(current_user):
            raise ForbiddenException("You can only edit your own comments")
        comment.comment = data.comment
        comment = self.comments.update(comment)
        return self.comments.get_with_user(comment.id)

    def delete(self, comment_id: int, current_user: User) -> None:
        comment = self.comments.get(comment_id)
        if not comment:
            raise NotFoundException("Comment not found")
        if comment.user_id != current_user.id and not is_admin(current_user):
            raise ForbiddenException("You can only delete your own comments")
        self.comments.delete(comment)
