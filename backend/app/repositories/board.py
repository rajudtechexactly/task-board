from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.board import Board
from app.repositories.base import BaseRepository


class BoardRepository(BaseRepository[Board]):
    def __init__(self, db: Session):
        super().__init__(Board, db)

    def list_by_project(self, project_id: int) -> List[Board]:
        stmt = (
            select(Board)
            .where(Board.project_id == project_id)
            .order_by(Board.position)
        )
        return list(self.db.scalars(stmt).all())

    def create_default_boards(self, project_id: int) -> List[Board]:
        defaults = [
            ("Todo", 0),
            ("In Progress", 1),
            ("Done", 2),
        ]
        boards = [
            Board(project_id=project_id, name=name, position=pos)
            for name, pos in defaults
        ]
        self.db.add_all(boards)
        self.db.commit()
        return boards
