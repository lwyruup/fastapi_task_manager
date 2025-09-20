from typing import Optional, List
from pydantic import BaseModel, ConfigDict

class BoardIn(BaseModel):
    project_id: int
    name: str

class BoardOut(BaseModel):
    id: int
    project_id: int
    name: str
    model_config = ConfigDict(from_attributes=True)

class ColumnIn(BaseModel):
    board_id: int
    name: str

class ColumnOut(BaseModel):
    id: int
    board_id: int
    name: str
    order: int
    model_config = ConfigDict(from_attributes=True)

class ColumnReorderItem(BaseModel):
    id: int
    order: int

class TaskIn(BaseModel):
    column_id: int
    title: str
    description: Optional[str] = None
    assignee_id: Optional[int] = None

class TaskOut(BaseModel):
    id: int
    column_id: int
    title: str
    description: Optional[str] = None
    assignee_id: Optional[int] = None
    order: int
    model_config = ConfigDict(from_attributes=True)

class TaskMoveIn(BaseModel):
    to_column_id: int