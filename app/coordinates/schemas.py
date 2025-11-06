from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class CoordinateBase(BaseModel):
    wgs84_lat: Optional[float] = None
    wgs84_lng: Optional[float] = None
    twd97_x: Optional[float] = None
    twd97_y: Optional[float] = None
    order: Optional[int] = None


class CoordinateCreate(CoordinateBase):
    project_id: int


class CoordinateUpdate(BaseModel):
    wgs84_lat: Optional[float] = None
    wgs84_lng: Optional[float] = None
    twd97_x: Optional[float] = None
    twd97_y: Optional[float] = None
    order: Optional[int] = None


class CoordinateResponse(CoordinateBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    project_id: int
    created_at: datetime
