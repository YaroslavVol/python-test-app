from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict

from app.enums.status import Status

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=30)
    description: str = Field(..., min_length=1, max_length=250)

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[Status] = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    status: Status
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

class TaskDelete(BaseModel):
    id: int