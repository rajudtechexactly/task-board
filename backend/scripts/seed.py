"""Seed the database with demo data.

Usage (from the backend/ directory):
    python -m scripts.seed
"""
from datetime import datetime, timedelta, timezone

from app.core.security import hash_password
from app.database.session import SessionLocal
from app.models.board import Board
from app.models.comment import Comment
from app.models.project import Project
from app.models.task import Task, TaskPriority, TaskStatus
from app.models.user import User, UserRole


def run() -> None:
    db = SessionLocal()
    try:
        if db.query(User).count() > 0:
            print("Database already has users; skipping seed.")
            return

        admin = User(
            name="Admin User",
            email="admin@taskboard.com",
            password_hash=hash_password("password123"),
            role=UserRole.ADMIN,
        )
        raju = User(
            name="Raju",
            email="raju@taskboard.com",
            password_hash=hash_password("password123"),
            role=UserRole.MEMBER,
        )
        priya = User(
            name="Priya",
            email="priya@taskboard.com",
            password_hash=hash_password("password123"),
            role=UserRole.MEMBER,
        )
        db.add_all([admin, raju, priya])
        db.flush()

        project = Project(
            name="Website Redesign",
            description="Revamp the company marketing website.",
            created_by=admin.id,
        )
        db.add(project)
        db.flush()

        db.add_all(
            [
                Board(project_id=project.id, name="Todo", position=0),
                Board(project_id=project.id, name="In Progress", position=1),
                Board(project_id=project.id, name="Done", position=2),
            ]
        )

        now = datetime.now(timezone.utc)
        tasks = [
            Task(
                project_id=project.id,
                title="Design homepage mockup",
                description="Create a high-fidelity mockup in Figma.",
                status=TaskStatus.IN_PROGRESS,
                priority=TaskPriority.HIGH,
                due_date=now + timedelta(days=3),
                assigned_to=priya.id,
                created_by=admin.id,
                position=0,
            ),
            Task(
                project_id=project.id,
                title="Set up CI pipeline",
                description="GitHub Actions for build and test.",
                status=TaskStatus.TODO,
                priority=TaskPriority.MEDIUM,
                due_date=now + timedelta(days=7),
                assigned_to=raju.id,
                created_by=admin.id,
                position=0,
            ),
            Task(
                project_id=project.id,
                title="Write project README",
                description="Document setup and usage.",
                status=TaskStatus.DONE,
                priority=TaskPriority.LOW,
                assigned_to=raju.id,
                created_by=raju.id,
                position=0,
            ),
        ]
        db.add_all(tasks)
        db.flush()

        db.add(
            Comment(
                task_id=tasks[0].id,
                user_id=admin.id,
                comment="Looks great so far, keep going!",
            )
        )
        db.commit()
        print("Seed complete.")
        print("Login with admin@taskboard.com / password123")
    finally:
        db.close()


if __name__ == "__main__":
    run()
