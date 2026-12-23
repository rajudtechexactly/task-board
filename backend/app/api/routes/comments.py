"""Edit and delete a comment. Listing and adding comments is in tasks.py."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.comment import CommentOut, CommentUpdate
from app.schemas.common import Message
from app.services.comment import CommentService

router = APIRouter(prefix="/comments", tags=["Comments"])


@router.put("/{comment_id}", response_model=CommentOut)
def update_comment(
    comment_id: int,
    data: CommentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return CommentService(db).update(comment_id, data, current_user)


@router.delete("/{comment_id}", response_model=Message)
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    CommentService(db).delete(comment_id, current_user)
    return {"detail": "Comment deleted successfully"}
