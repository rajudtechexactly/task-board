from fastapi import APIRouter

from app.api.deps import CurrentUser, DbSession
from app.schemas.comment import CommentOut, CommentUpdate
from app.schemas.common import Message
from app.services.comment import CommentService

router = APIRouter(prefix="/comments", tags=["Comments"])


@router.put("/{comment_id}", response_model=CommentOut, summary="Edit a comment")
def update_comment(
    comment_id: int,
    data: CommentUpdate,
    db: DbSession,
    current_user: CurrentUser,
) -> CommentOut:
    return CommentService(db).update(comment_id, data, current_user)


@router.delete("/{comment_id}", response_model=Message, summary="Delete a comment")
def delete_comment(
    comment_id: int, db: DbSession, current_user: CurrentUser
) -> Message:
    CommentService(db).delete(comment_id, current_user)
    return Message(detail="Comment deleted successfully")
