from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    work_place = Column(String(50))
    work_place2 = Column(String(50))
    work_manage = Column(String(50))
    work_station = Column(String(50))
    work_name = Column(String(200), nullable=False)
    work_benefit = Column(String(50))
    waterway_type = Column(String(100))  # 水路分類
    benefit_description = Column(String(500))  # 效益說明
    work_place_water = Column(String(50))
    work_place_detail = Column(String(50))
    work_water_check = Column(Boolean, default=False)
    work_start_date = Column(DateTime)
    work_end_date = Column(DateTime)
    job_length = Column(Float)
    job_cost = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    coordinates = relationship("Coordinate", back_populates="project", cascade="all, delete-orphan")
    images = relationship("ProjectImage", back_populates="project", cascade="all, delete-orphan")
