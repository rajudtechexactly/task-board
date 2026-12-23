from app.models.comment import Comment
from app.repositories.base import BaseRepository
from app.utils.pagination import paginate


class CommentRepository(BaseRepository):
    model = Comment

    def list_by_task(self, task_id: int, page: int, size: int) -> dict:
        query = (
            self.db.query(Comment)
            .filter(Comment.task_id == task_id)
            .order_by(Comment.created_at)  # oldest first, like a chat
        )
        return paginate(query, page, size)
