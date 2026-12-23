"""Shared setup for all the tests. pytest loads this file by itself."""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.config import settings
from app.api.deps import get_db
from app.database.base import Base
from app.main import app


@pytest.fixture()
def client(monkeypatch):
    """Give each test a fake browser and a new, empty database.

    The tests use SQLite in memory, so your real PostgreSQL data is safe.
    """
    # Do not let the values in your own .env change the test results.
    monkeypatch.setattr(settings, "SUPER_ADMIN_EMAIL", "")

    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    # SQLite ignores foreign keys (and CASCADE) unless we switch them on.
    @event.listens_for(engine, "connect")
    def turn_on_foreign_keys(connection, _):
        connection.execute("PRAGMA foreign_keys=ON")

    TestingSession = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)  # create the tables

    def get_test_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    # Tell FastAPI: when a route asks for get_db, use get_test_db instead.
    app.dependency_overrides[get_db] = get_test_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    engine.dispose()


def auth_headers(client, name="Admin", email="admin@example.com", password="password123"):
    """Register a user and return the header that proves who they are."""
    resp = client.post(
        "/api/auth/register",
        json={"name": name, "email": email, "password": password},
    )
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
