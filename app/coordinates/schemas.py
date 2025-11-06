from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class CoordinateBase(BaseModel):
    twd97_x: float
    twd97_y: float
    description: Optional[str] = Field(None, max_length=50)  # 起點/終點/會勘點
    order: Optional[int] = None


class CoordinateCreate(CoordinateBase):
    project_id: int


class CoordinateUpdate(BaseModel):
    twd97_x: Optional[float] = None
    twd97_y: Optional[float] = None
    description: Optional[str] = Field(None, max_length=50)
    order: Optional[int] = None


class CoordinateResponse(CoordinateBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    project_id: int
    created_at: datetime
