from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.projects import models, schemas

router = APIRouter(prefix="/api/projects", tags=["projects"])


@router.post("/", response_model=schemas.ProjectResponse, status_code=201)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    new_project = models.Project(**project.model_dump())
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return new_project


@router.get("/", response_model=List[schemas.ProjectResponse])
def get_projects(
    skip: int = 0,
    limit: int = 100,
    work_place: str = None,
    work_manage: str = None,
    work_station: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Project)
    
    if work_place:
        query = query.filter(models.Project.work_place == work_place)
    if work_manage:
        query = query.filter(models.Project.work_manage == work_manage)
    if work_station:
        query = query.filter(models.Project.work_station == work_station)
    
    projects = query.offset(skip).limit(limit).all()
    return projects


@router.get("/{project_id}", response_model=schemas.ProjectResponse)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(models.Project).filter(
        models.Project.id == project_id
    ).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.put("/{project_id}", response_model=schemas.ProjectResponse)
def update_project(
    project_id: int,
    project_update: schemas.ProjectUpdate,
    db: Session = Depends(get_db)
):
    project = db.query(models.Project).filter(
        models.Project.id == project_id
    ).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    update_data = project_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(project, key, value)
    
    db.commit()
    db.refresh(project)
    return project


@router.delete("/{project_id}", status_code=204)
def delete_project(project_id: int, db: Session = Depends(get_db)):
    """刪除專案及其所有相關資料（包含圖片檔案）"""
    import shutil
    from pathlib import Path
    from app.config import IMAGES_DIR
    
    project = db.query(models.Project).filter(
        models.Project.id == project_id
    ).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # 刪除專案圖片目錄（包含所有圖片檔案）
    project_image_dir = IMAGES_DIR / f"project_{project_id}"
    if project_image_dir.exists():
        try:
            shutil.rmtree(project_image_dir)
        except Exception as e:
            print(f"警告：刪除圖片目錄失敗 {project_image_dir}: {e}")
    
    # 刪除資料庫記錄（會自動級聯刪除 coordinates 和 images 記錄）
    db.delete(project)
    db.commit()
    return None
