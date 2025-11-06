from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class ImageBase(BaseModel):
    image_type: str = Field(..., pattern="^(close_up|far|design)$")  # 限制為三種類型
    file_name: Optional[str] = Field(None, max_length=255)
    file_path: Optional[str] = Field(None, max_length=500)
    mime_type: Optional[str] = Field(None, max_length=50)
    file_size: Optional[int] = None


class ImageCreate(ImageBase):
    project_id: int


class ImageUpdate(BaseModel):
    image_type: Optional[str] = Field(None, pattern="^(close_up|far|design)$")
    file_name: Optional[str] = Field(None, max_length=255)
    file_path: Optional[str] = Field(None, max_length=500)
    mime_type: Optional[str] = Field(None, max_length=50)
    file_size: Optional[int] = None


class ImageResponse(ImageBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    project_id: int
    created_at: datetime
    updated_at: datetime
