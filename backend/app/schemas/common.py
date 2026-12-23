"""Schemas that the other schema files use."""
from pydantic import BaseModel, ConfigDict


class OutSchema(BaseModel):
    """Parent of the ...Out classes.

    from_attributes=True lets Pydantic read a database object (user.name) and
    not only a dictionary (user["name"]).
    """

    model_config = ConfigDict(from_attributes=True)


class Page(BaseModel):
    """Parent of the ...Page classes. Each child adds its own `items` list."""

    total: int  # how many rows exist in total
    page: int  # which page this is
    size: int  # how many rows fit on one page
    pages: int  # how many pages exist


class Message(BaseModel):
    """A simple answer, for example {"detail": "Task deleted successfully"}."""

    detail: str
