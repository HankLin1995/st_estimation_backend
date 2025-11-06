from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class ProjectImage(Base):
    __tablename__ = "project_images"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    image_type = Column(String(20), nullable=False)  # 'close_up' (近照), 'far' (遠照), 'design' (設計圖)
    file_name = Column(String(255))
    file_path = Column(String(500))
    mime_type = Column(String(50))  # image/jpeg, image/png, etc.
    file_size = Column(Integer)  # 檔案大小（bytes）
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    project = relationship("Project", back_populates="images")
