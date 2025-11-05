from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class CoordinateBase(BaseModel):
    lat: Optional[float] = None
    lon: Optional[float] = None
    twd97_x: Optional[float] = None
    twd97_y: Optional[float] = None
    label: Optional[str] = Field(None, max_length=50)
    order: Optional[int] = None


class CoordinateCreate(CoordinateBase):
    project_id: str = Field(..., max_length=50)


class CoordinateUpdate(BaseModel):
    lat: Optional[float] = None
    lon: Optional[float] = None
    twd97_x: Optional[float] = None
    twd97_y: Optional[float] = None
    label: Optional[str] = Field(None, max_length=50)
    order: Optional[int] = None


class CoordinateResponse(CoordinateBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    project_id: str
    created_at: datetime
