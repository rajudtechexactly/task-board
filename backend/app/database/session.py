"""The connection between Python and PostgreSQL."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

# The engine manages the real connections to PostgreSQL.
# pool_pre_ping=True checks that a connection is still alive before using it.
engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)

# SessionLocal() gives us a new session. A session is one conversation with
# the database: we ask questions, make changes, then commit (save) them.
SessionLocal = sessionmaker(bind=engine)


def get_db():
    """Give a database session to a route, and close it when the route is done.

    `yield` hands over the session and pauses here. After the request is
    finished, the code continues and `finally` closes the session, even if
    there was an error.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
