from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class ProjectBase(BaseModel):
    project_id: str = Field(..., max_length=50)
    work_place: Optional[str] = Field(None, max_length=50)
    work_place2: Optional[str] = Field(None, max_length=50)
    work_manage: Optional[str] = Field(None, max_length=50)
    work_station: Optional[str] = Field(None, max_length=50)
    work_name: str = Field(..., max_length=200)
    work_benefit: Optional[str] = Field(None, max_length=50)
    work_place_water: Optional[str] = Field(None, max_length=50)
    work_place_detail: Optional[str] = Field(None, max_length=50)
    work_water_check: Optional[bool] = False
    work_start_date: Optional[datetime] = None
    work_end_date: Optional[datetime] = None
    job_length: Optional[float] = None
    job_cost: Optional[float] = None


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(BaseModel):
    work_place: Optional[str] = Field(None, max_length=50)
    work_place2: Optional[str] = Field(None, max_length=50)
    work_manage: Optional[str] = Field(None, max_length=50)
    work_station: Optional[str] = Field(None, max_length=50)
    work_name: Optional[str] = Field(None, max_length=200)
    work_benefit: Optional[str] = Field(None, max_length=50)
    work_place_water: Optional[str] = Field(None, max_length=50)
    work_place_detail: Optional[str] = Field(None, max_length=50)
    work_water_check: Optional[bool] = None
    work_start_date: Optional[datetime] = None
    work_end_date: Optional[datetime] = None
    job_length: Optional[float] = None
    job_cost: Optional[float] = None


class ProjectResponse(ProjectBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    updated_at: datetime
