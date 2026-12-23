"""The database work that is the same for every table."""
from sqlalchemy.orm import Session


class BaseRepository:
    """Parent of all repositories.

    Each child only says which table it works with, for example `model = Task`.
    Then it can use get, create, update and delete without writing them again.
    """

    model = None  # each child class replaces this with its own table

    def __init__(self, db: Session):
        self.db = db

    def get(self, id: int):
        """Find one row by its id. Returns None if it does not exist."""
        return self.db.get(self.model, id)

    def create(self, row):
        """Save a new row. After the commit, row.id has a value."""
        self.db.add(row)
        self.db.commit()
        return row

    def update(self, row):
        """Save the changes we made to a row.

        The session already knows which fields we changed, so commit is enough.
        """
        self.db.commit()
        return row

    def delete(self, row) -> None:
        self.db.delete(row)
        self.db.commit()
