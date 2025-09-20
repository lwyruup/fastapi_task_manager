from typing import List, Optional
from app.tasks.models import Board, Column, Task
from sqlalchemy import select, update, func
from fastapi import HTTPException, status
from app.tasks.models import Task
from sqlalchemy.ext.asyncio import AsyncSession

class BoardService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, project_id: int, name: str) -> Board:
        board = Board(project_id=project_id, name=name)
        self.db.add(board)
        await self.db.commit()
        await self.db.refresh(board)
        return board

    async def list_by_project(self, project_id: int) -> List[Board]:
        res = await self.db.execute(select(Board).where(Board.project_id == project_id).order_by(Board.id.asc()))
        return list(res.scalars().all())

class ColumnService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def _next_order(self, board_id: int) -> int:
        res = await self.db.execute(select(func.coalesce(func.max(Column.order), -1)).where(Column.board_id == board_id))
        max_order = res.scalar_one()
        return max_order + 1

    async def create(self, board_id: int, name: str) -> Column:
        col = Column(board_id=board_id, name=name, order=await self._next_order(board_id))
        self.db.add(col)
        await self.db.commit()
        await self.db.refresh(col)
        return col

    async def reorder(self, items: List[dict]) -> None:
        # items: [{'id': 1, 'order': 0}, ...]
        for it in items:
            await self.db.execute(update(Column).where(Column.id == it["id"]).values(order=it["order"]))
        await self.db.commit()

class TaskService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def _next_order(self, column_id: int) -> int:
        res = await self.db.execute(select(func.coalesce(func.max(Task.order), -1)).where(Task.column_id == column_id))
        max_order = res.scalar_one()
        return max_order + 1

    async def create(self, column_id: int, title: str, description: Optional[str], assignee_id: Optional[int]) -> Task:
        # для Py3.9 можно аннотации убрать, логика не меняется
        task = Task(
            column_id=column_id,
            title=title,
            description=description,
            assignee_id=assignee_id,
            order=await self._next_order(column_id),
        )
        self.db.add(task)
        await self.db.commit()
        await self.db.refresh(task)
        return task

    async def update(self, task_id: int, **fields) -> Task:
        res = await self.db.execute(select(Task).where(Task.id == task_id))
        task = res.scalar_one()
        for k, v in fields.items():
            setattr(task, k, v)
        await self.db.commit()
        await self.db.refresh(task)
        return task

    async def move(self, task_id: int, to_column_id: int, to_order: Optional[int] = None) -> Task:
        task = await self.db.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

        # 1) закрываем “дыру” в исходной колонке
        await self.db.execute(
            update(Task)
            .where(Task.column_id == task.column_id, Task.order > task.order)
            .values(order=Task.order - 1)
        )

        # 2) считаем новую позицию в целевой колонке
        if to_order is None:
            res = await self.db.execute(
                select(func.max(Task.order)).where(Task.column_id == to_column_id)
            )
            max_order = res.scalar()
            new_order = 0 if max_order is None else max_order + 1
        else:
            new_order = to_order
            # сдвигаем вправо те, что стоят на этом месте и правее
            await self.db.execute(
                update(Task)
                .where(Task.column_id == to_column_id, Task.order >= new_order)
                .values(order=Task.order + 1)
            )

        # 3) применяем перенос
        task.column_id = to_column_id
        task.order = new_order
        await self.db.commit()
        await self.db.refresh(task)
        return task