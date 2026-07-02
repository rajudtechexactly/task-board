"""Promote (or change) a user's role from the command line.

Usage (from the backend/ directory):
    python -m scripts.promote <email> [super_admin|admin|member]

Defaults to super_admin when no role is given.
"""
import sys

from app.database.session import SessionLocal
from app.models.user import UserRole
from app.repositories.user import UserRepository


def run() -> None:
    if len(sys.argv) < 2:
        print("Usage: python -m scripts.promote <email> [role]")
        raise SystemExit(1)

    email = sys.argv[1]
    role_str = (sys.argv[2] if len(sys.argv) > 2 else "super_admin").lower()
    try:
        role = UserRole(role_str)
    except ValueError:
        print(f"Invalid role '{role_str}'. Choose: super_admin, admin, member")
        raise SystemExit(1)

    db = SessionLocal()
    try:
        repo = UserRepository(db)
        user = repo.get_by_email(email)
        if not user:
            print(f"No user found with email '{email}'")
            raise SystemExit(1)
        user.role = role
        repo.update(user)
        print(f"'{user.name}' <{user.email}> is now {role.value}")
    finally:
        db.close()


if __name__ == "__main__":
    run()
