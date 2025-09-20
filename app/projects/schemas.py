from pydantic import BaseModel, ConfigDict

class ProjectIn(BaseModel):
    name: str
    key: str



class ProjectOut(BaseModel):
    id: int
    name: str
    key: str
    model_config = ConfigDict(from_attributes=True)