# migrations/env.py
import os, sys
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from logging.config import fileConfig
from alembic import context
from sqlalchemy import create_engine, pool

from app.db.base import Base
from app.core.config import settings
# Импорты моделей нужны, чтобы они попали в Base.metadata (IDE может считать их "неиспользуемыми")
from app.auth.models import User  # noqa
from app.projects.models import Project  # noqa
from app.tasks.models import Board, Column, Task  # noqa

config = context.config
if config.config_file_name:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

def get_url():
    return settings.SYNC_DATABASE_URL
    # return url.replace("postgresql+asyncpg", "postgresql+psycopg2")

def run_migrations_offline():
    context.configure(url=get_url(), target_metadata=target_metadata,
                      literal_binds=True, compare_type=True)
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = create_engine(get_url(), poolclass=pool.NullPool)
    with connectable.connect() as conn:
        context.configure(connection=conn, target_metadata=target_metadata, compare_type=True)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()