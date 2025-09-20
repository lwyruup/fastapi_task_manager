from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import create_access_token
from app.core.deps import get_db, get_current_user
from app.auth.schemas import SignupIn, LoginIn, TokenOut, UserOut
from app.auth.service import UserService, User

router = APIRouter()

@router.post("/signup", response_model=UserOut, status_code=201)
async def signup(payload: SignupIn, db: AsyncSession = Depends(get_db)):
    svc = UserService(db)
    exists = await svc.get_by_email(payload.email)
    if exists:
        raise HTTPException(status_code=409, detail="Email already registered")
    user = await svc.create(payload.email, payload.password)
    return user

@router.post("/login", response_model=TokenOut)
async def login(payload: LoginIn, db: AsyncSession = Depends(get_db)):
    svc = UserService(db)
    user = await svc.verify(payload.email, payload.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token(sub=user.email)
    return TokenOut(access_token=token)

@router.get("/me", response_model=UserOut)
async def me(current: User = Depends(get_current_user)):
    return current