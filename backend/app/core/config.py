"""All the settings of the app live here.

Pydantic reads the values from the `.env` file. If a value is missing there,
the default written below is used.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # extra="ignore" means: do not crash if .env has a name we don't list here.
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # App
    PROJECT_NAME: str = "TaskBoard"
    VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api"

    # Database
    DB_HOST: str = "127.0.0.1"
    DB_PORT: int = 5432
    DB_DATABASE: str = "task_board"
    DB_USERNAME: str = "postgres"
    DB_PASSWORD: str = "techexactly"

    # Login token (JWT)
    SECRET_KEY: str = "change-this-super-secret-key-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 1440 minutes = 24 hours

    # Whoever registers with this email becomes super admin. Empty = disabled.
    SUPER_ADMIN_EMAIL: str = ""
    # These two are used only by scripts/seed_superadmin.py
    SUPER_ADMIN_NAME: str = "Super Admin"
    SUPER_ADMIN_PASSWORD: str = "admin123"

    # Websites that are allowed to call this API, separated by commas.
    BACKEND_CORS_ORIGINS: str = (
        "http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173"
    )

    # @property lets us write settings.DATABASE_URL, without brackets ().
    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql+psycopg2://{self.DB_USERNAME}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_DATABASE}"
        )


# Create the settings once. Every other file imports this same object.
settings = Settings()
