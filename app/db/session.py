from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.core.config import settings

# async engine для приложения (SQLite: sqlite+aiosqlite, Postgres: postgresql+asyncpg)
engine = create_async_engine(settings.DATABASE_URL, echo=False, future=True)

# то самое имя, которого не хватало в deps.py
async_session = async_sessionmaker(
    engine,
    expire_on_commit=False,
    class_=AsyncSession,
)