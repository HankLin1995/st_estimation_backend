from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Coordinate(Base):
    __tablename__ = "coordinates"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    twd97_x = Column(Float, nullable=False)  # TWD97 X 座標
    twd97_y = Column(Float, nullable=False)  # TWD97 Y 座標
    description = Column(String(50))  # 敘述：起點/終點/會勘點
    order = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

    project = relationship("Project", back_populates="coordinates")
