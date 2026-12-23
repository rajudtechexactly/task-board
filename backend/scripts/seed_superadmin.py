"""Seed (or ensure) a super admin user.

Safe to run many times: if the user already exists it is promoted to SUPER_ADMIN
(its password is left untouched); otherwise a new super admin is created.

Credentials come from settings / environment, with optional CLI overrides:
    SUPER_ADMIN_EMAIL     (default: admin@pms.com when unset)
    SUPER_ADMIN_NAME      (default: "Super Admin")
    SUPER_ADMIN_PASSWORD  (default: "admin123")

Usage (from the backend/ directory):
    python -m scripts.seed_superadmin
    python -m scripts.seed_superadmin <email> <password> [name]
"""
import sys

from app.core.config import settings
from app.core.security import hash_password
from app.database.session import SessionLocal
from app.models.user import User, UserRole
from app.repositories.user import UserRepository

DEFAULT_EMAIL = "admin@pms.com"


def run() -> None:
    email = settings.SUPER_ADMIN_EMAIL
    password = settings.SUPER_ADMIN_PASSWORD
    name = settings.SUPER_ADMIN_NAME

    # Words typed in the terminal win over the values from .env
    if len(sys.argv) > 1:
        email = sys.argv[1]
    if len(sys.argv) > 2:
        password = sys.argv[2]
    if len(sys.argv) > 3:
        name = sys.argv[3]

    if email == "":
        email = DEFAULT_EMAIL

    email = email.strip().lower()

    db = SessionLocal()
    try:
        repo = UserRepository(db)
        existing = repo.get_by_email(email)
        if existing:
            if existing.role != UserRole.SUPER_ADMIN:
                existing.role = UserRole.SUPER_ADMIN
                repo.update(existing)
                print(f"Promoted existing user '{email}' to super admin.")
            else:
                print(f"Super admin '{email}' already exists; nothing to do.")
            return

        user = User(
            name=name,
            email=email,
            password_hash=hash_password(password),
            role=UserRole.SUPER_ADMIN,
        )
        repo.create(user)
        print("Super admin created.")
        print(f"  email:    {email}")
        print(f"  password: {password}")
        print("  >> Change this password after first login.")
    finally:
        db.close()


if __name__ == "__main__":
    run()
