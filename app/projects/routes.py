from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_db, get_current_user
from app.projects.schemas import ProjectIn, ProjectOut
from app.projects.service import ProjectService

router = APIRouter()

@router.post("/", response_model=ProjectOut, status_code=201)
async def create_project(
    payload: ProjectIn,
    db: AsyncSession = Depends(get_db),
    _user = Depends(get_current_user),  # только аутентифицированные
):
    svc = ProjectService(db)
    try:
        return await svc.create(payload.name, payload.key)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[ProjectOut])
async def list_projects(
    db: AsyncSession = Depends(get_db),
    _user = Depends(get_current_user),
):
    svc = ProjectService(db)
    return await svc.list()