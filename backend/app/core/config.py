from functools import lru_cache
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    # App
    PROJECT_NAME: str = "TaskBoard"
    API_V1_PREFIX: str = "/api"
    VERSION: str = "1.0.0"

    # Database
    DB_HOST: str = "127.0.0.1"
    DB_PORT: int = 5432
    DB_DATABASE: str = "task_board"
    DB_USERNAME: str = "postgres"
    DB_PASSWORD: str = "techexactly"

    # JWT
    SECRET_KEY: str = "change-this-super-secret-key-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    # If a user registers with this email they are granted the SUPER_ADMIN role.
    # Leave empty to disable automatic super-admin bootstrapping.
    SUPER_ADMIN_EMAIL: str = ""
    # Defaults used by the super-admin seeder (scripts/seed_superadmin.py).
    SUPER_ADMIN_NAME: str = "Super Admin"
    SUPER_ADMIN_PASSWORD: str = "admin123"
    # When true, the Docker entrypoint runs the super-admin seeder on startup.
    SEED_SUPER_ADMIN: bool = False

    # CORS — comma-separated list of allowed origins.
    BACKEND_CORS_ORIGINS: str = (
        "http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173"
    )

    @property
    def cors_origins(self) -> List[str]:
        return [o.strip() for o in self.BACKEND_CORS_ORIGINS.split(",") if o.strip()]

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql+psycopg2://{self.DB_USERNAME}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_DATABASE}"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
