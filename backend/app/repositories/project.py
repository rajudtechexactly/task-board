from sqlalchemy import or_

from app.models.project import Project
from app.repositories.base import BaseRepository
from app.utils.pagination import paginate


class ProjectRepository(BaseRepository):
    model = Project

    def list(self, page: int, size: int, search: str | None) -> dict:
        query = self.db.query(Project)

        if search:
            # ilike = search inside the text, ignoring capital and small letters.
            # % means "any text", so %web% finds "My Website".
            pattern = f"%{search}%"
            query = query.filter(
                or_(Project.name.ilike(pattern), Project.description.ilike(pattern))
            )

        query = query.order_by(Project.created_at.desc())  # newest first
        return paginate(query, page, size)
