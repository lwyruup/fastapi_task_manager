from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
import logging
from app.projects.models import Project

log = logging.getLogger("app.projects")

class ProjectService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, name: str, key: str) -> Project:
        pr = Project(name=name, key=key)
        self.db.add(pr)
        try:
            await self.db.commit()
        except IntegrityError as e:
            await self.db.rollback()
            log.info("Project key conflict key=%s: %r", key, e)
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Project key already exists",
            )
        await self.db.refresh(pr)
        return pr

    async def list(self) -> list[Project]:
        res = await self.db.execute(select(Project).order_by(Project.id.desc()))
        return list(res.scalars().all())