from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Response
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List, Optional
from pathlib import Path
from app.database import get_db
from app.images import models, schemas
from app.images.utils import save_image_file, delete_image_file, get_image_file
from app.projects.models import Project

router = APIRouter(prefix="/api/images", tags=["images"])


@router.post("/", response_model=schemas.ImageResponse, status_code=201)
def create_image(image: schemas.ImageCreate, db: Session = Depends(get_db)):
    """新增專案圖片（僅記錄資訊）"""
    # 檢查專案是否存在
    project = db.query(Project).filter(Project.id == image.project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    new_image = models.ProjectImage(**image.model_dump())
    db.add(new_image)
    db.commit()
    db.refresh(new_image)
    return new_image


@router.post("/upload/{project_id}", response_model=schemas.ImageResponse, status_code=201)
async def upload_image(
    project_id: int,
    image_type: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """上傳專案圖片檔案"""
    # 檢查專案是否存在
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # 驗證圖片類型
    if image_type not in ['近照', '遠照', '設計圖']:
        raise HTTPException(status_code=400, detail="Invalid image_type. Must be '近照', '遠照', or '設計圖'")
    
    try:
        # 讀取檔案內容
        file_content = await file.read()
        
        # 儲存圖片檔案
        file_info = save_image_file(
            project_id=project_id,
            image_type=image_type,
            file_content=file_content,
            file_name=file.filename,
            mime_type=file.content_type
        )
        
        # 建立資料庫記錄
        new_image = models.ProjectImage(
            project_id=project_id,
            image_type=image_type,
            file_name=file_info["file_name"],
            file_path=file_info["file_path"],
            mime_type=file_info["mime_type"],
            file_size=file_info["file_size"]
        )
        
        db.add(new_image)
        db.commit()
        db.refresh(new_image)
        
        return new_image
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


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
        if image_type not in ['近照', '遠照', '設計圖']:
            raise HTTPException(status_code=400, detail="Invalid image_type. Must be '近照', '遠照', or '設計圖'")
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


@router.get("/download/{image_id}")
def download_image(image_id: int, db: Session = Depends(get_db)):
    """下載圖片檔案"""
    from app.config import BASE_DIR
    
    image = db.query(models.ProjectImage).filter(
        models.ProjectImage.id == image_id
    ).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    
    if not image.file_path:
        raise HTTPException(status_code=404, detail="Image file not found")
    
    try:
        # 使用 FileResponse 直接返回檔案
        full_path = BASE_DIR / image.file_path
        if not full_path.exists():
            raise HTTPException(status_code=404, detail="Image file not found on disk")
        
        return FileResponse(
            path=str(full_path),
            media_type=image.mime_type or "image/jpeg"
        )
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        error_detail = traceback.format_exc()
        raise HTTPException(status_code=500, detail=f"Download failed: {error_detail}")


@router.delete("/{image_id}", status_code=204)
def delete_image(image_id: int, db: Session = Depends(get_db)):
    """刪除圖片（包含檔案）"""
    image = db.query(models.ProjectImage).filter(
        models.ProjectImage.id == image_id
    ).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    
    # 刪除實體檔案
    if image.file_path:
        delete_image_file(image.file_path)
    
    # 刪除資料庫記錄
    db.delete(image)
    db.commit()
    return None
