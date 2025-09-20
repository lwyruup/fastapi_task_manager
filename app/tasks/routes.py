from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_db, get_current_user
from app.tasks.schemas import (
    BoardIn, BoardOut,
    ColumnIn, ColumnOut, ColumnReorderItem,
    TaskIn, TaskOut, TaskMoveIn
)
from app.tasks.service import BoardService, ColumnService, TaskService
from app.auth.service import User  # для type hints

router = APIRouter()

# Boards
@router.post("/boards", response_model=BoardOut, status_code=201)
async def create_board(payload: BoardIn, db: AsyncSession = Depends(get_db), _user: User = Depends(get_current_user)):
    return await BoardService(db).create(payload.project_id, payload.name)

@router.get("/boards", response_model=List[BoardOut])
async def list_boards(project_id: int = Query(...), db: AsyncSession = Depends(get_db), _user: User = Depends(get_current_user)):
    return await BoardService(db).list_by_project(project_id)

# Columns
@router.post("/columns", response_model=ColumnOut, status_code=201)
async def create_column(payload: ColumnIn, db: AsyncSession = Depends(get_db), _user: User = Depends(get_current_user)):
    return await ColumnService(db).create(payload.board_id, payload.name)

@router.patch("/columns/reorder", status_code=204)
async def reorder_columns(items: List[ColumnReorderItem], db: AsyncSession = Depends(get_db), _user: User = Depends(get_current_user)):
    await ColumnService(db).reorder([it.model_dump() for it in items])
    return None

# Tasks
@router.post("/tasks", response_model=TaskOut, status_code=201)
async def create_task(payload: TaskIn, db: AsyncSession = Depends(get_db), _user: User = Depends(get_current_user)):
    return await TaskService(db).create(payload.column_id, payload.title, payload.description, payload.assignee_id)

@router.patch("/tasks/{task_id}", response_model=TaskOut)
async def update_task(task_id: int, payload: TaskIn, db: AsyncSession = Depends(get_db), _user: User = Depends(get_current_user)):
    return await TaskService(db).update(
        task_id,
        column_id=payload.column_id,
        title=payload.title,
        description=payload.description,
        assignee_id=payload.assignee_id,
    )

@router.patch("/tasks/{task_id}/move", response_model=TaskOut)
async def move_task(task_id: int, payload: TaskMoveIn, db: AsyncSession = Depends(get_db), _user: User = Depends(get_current_user)):
    return await TaskService(db).move(task_id, payload.to_column_id)