from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from app.auth.models import User
from app.core.security import hash_password, verify_password
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
import logging

log = logging.getLogger("app.auth")


class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_email(self, email: str) -> Optional[User]:
        res = await self.db.execute(select(User).where(User.email == email))
        return res.scalar_one_or_none()

    async def create(self, email: str, password: str) -> User:
        user = User(email=email, hashed_password=hash_password(password))
        self.db.add(user)
        try:
            await self.db.commit()
        except IntegrityError as e:
            await self.db.rollback()
            log.info("Signup conflict for email=%s: %r", email, e)
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists",
            )
        await self.db.refresh(user)
        return user

    async def verify(self, email: str, password: str) -> Optional[User]:
        user = await self.get_by_email(email)
        if user and verify_password(password, user.hashed_password):
            return user
        return None