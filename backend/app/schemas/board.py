from typing import List

from pydantic import BaseModel, ConfigDict

from app.schemas.task import TaskOut


class BoardColumn(BaseModel):
    id: int
    name: str
    status: str
    position: int
    tasks: List[TaskOut] = []


class BoardOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    project_id: int
    project_name: str
    columns: List[BoardColumn] = []
