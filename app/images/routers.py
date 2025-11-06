from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.images import models, schemas
from app.projects.models import Project

router = APIRouter(prefix="/api/images", tags=["images"])


@router.post("/", response_model=schemas.ImageResponse, status_code=201)
def create_image(image: schemas.ImageCreate, db: Session = Depends(get_db)):
    """新增專案圖片"""
    # 檢查專案是否存在
    project = db.query(Project).filter(Project.id == image.project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    new_image = models.ProjectImage(**image.model_dump())
    db.add(new_image)
    db.commit()
    db.refresh(new_image)
    return new_image


@router.get("/project/{project_id}", response_model=List[schemas.ImageResponse])
def get_project_images(project_id: int, image_type: str = None, db: Session = Depends(get_db)):
    """取得專案的所有圖片，可選擇性篩選圖片類型"""
    # 檢查專案是否存在
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    query = db.query(models.ProjectImage).filter(
        models.ProjectImage.project_id == project_id
    )
    
    # 如果指定圖片類型，進行篩選
    if image_type:
        if image_type not in ['close_up', 'far', 'design']:
            raise HTTPException(status_code=400, detail="Invalid image_type. Must be 'close_up', 'far', or 'design'")
        query = query.filter(models.ProjectImage.image_type == image_type)
    
    images = query.order_by(models.ProjectImage.created_at).all()
    return images


@router.get("/{image_id}", response_model=schemas.ImageResponse)
def get_image(image_id: int, db: Session = Depends(get_db)):
    """取得單一圖片"""
    image = db.query(models.ProjectImage).filter(
        models.ProjectImage.id == image_id
    ).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    return image


@router.put("/{image_id}", response_model=schemas.ImageResponse)
def update_image(
    image_id: int,
    image_update: schemas.ImageUpdate,
    db: Session = Depends(get_db)
):
    """更新圖片資訊"""
    image = db.query(models.ProjectImage).filter(
        models.ProjectImage.id == image_id
    ).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    
    update_data = image_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(image, key, value)
    
    db.commit()
    db.refresh(image)
    return image


@router.delete("/{image_id}", status_code=204)
def delete_image(image_id: int, db: Session = Depends(get_db)):
    """刪除圖片"""
    image = db.query(models.ProjectImage).filter(
        models.ProjectImage.id == image_id
    ).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    
    db.delete(image)
    db.commit()
    return None
