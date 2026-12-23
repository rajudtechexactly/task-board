from app.models.board import Board
from app.repositories.base import BaseRepository


class BoardRepository(BaseRepository):
    model = Board

    def list_by_project(self, project_id: int) -> list[Board]:
        return (
            self.db.query(Board)
            .filter(Board.project_id == project_id)
            .order_by(Board.position)
            .all()
        )

    def create_default_boards(self, project_id: int) -> None:
        """Every project gets these three columns."""
        self.db.add(Board(project_id=project_id, name="Todo", position=0))
        self.db.add(Board(project_id=project_id, name="In Progress", position=1))
        self.db.add(Board(project_id=project_id, name="Done", position=2))
        self.db.commit()
