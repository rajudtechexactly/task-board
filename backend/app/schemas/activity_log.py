from datetime import datetime

from app.schemas.common import OutSchema, Page
from app.schemas.user import UserBrief


class ActivityLogOut(OutSchema):
    id: int
    user_id: int
    project_id: int | None = None
    task_id: int | None = None
    action: str
    user: UserBrief | None = None
    created_at: datetime


class ActivityLogPage(Page):
    items: list[ActivityLogOut]
