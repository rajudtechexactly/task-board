from pydantic import BaseModel

from app.models.task import TaskStatus
from app.schemas.task import TaskOut


class BoardColumn(BaseModel):
    id: int
    name: str
    status: TaskStatus
    position: int
    tasks: list[TaskOut]


class BoardOut(BaseModel):
    project_id: int
    project_name: str
    columns: list[BoardColumn]
