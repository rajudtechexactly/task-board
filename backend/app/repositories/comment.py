from typing import List, Tuple

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload

from app.models.comment import Comment
from app.repositories.base import BaseRepository


class CommentRepository(BaseRepository[Comment]):
    def __init__(self, db: Session):
        super().__init__(Comment, db)

    def list_by_task(
        self, task_id: int, skip: int = 0, limit: int = 50
    ) -> Tuple[List[Comment], int]:
        base = select(Comment).where(Comment.task_id == task_id)
        total = (
            self.db.scalar(
                select(func.count()).select_from(Comment).where(Comment.task_id == task_id)
            )
            or 0
        )
        stmt = (
            base.options(joinedload(Comment.user))
            .order_by(Comment.created_at.asc())
            .offset(skip)
            .limit(limit)
        )
        items = list(self.db.scalars(stmt).all())
        return items, total

    def get_with_user(self, id: int):
        stmt = (
            select(Comment)
            .options(joinedload(Comment.user))
            .where(Comment.id == id)
        )
        return self.db.scalars(stmt).first()
