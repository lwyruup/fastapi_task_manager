from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Postgres
    DATABASE_URL: str = "postgresql+asyncpg://user:pass@localhost:5432/mydb"
    SYNC_DATABASE_URL: str = "postgresql://user:pass@localhost:5432/mydb"

    # Для SQLite (dev / тест)
    # DATABASE_URL: str = "sqlite+aiosqlite:///./test.db"   # async для приложения
    # SYNC_DATABASE_URL: str = "sqlite:///./test.db"        # sync для Alembic

    JWT_SECRET: str = "vatt"
    JWT_ALG: str = "HS256"
    ACCESS_EXPIRE_MIN: int = 15
    REFRESH_EXPIRE_DAYS: int = 7

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()