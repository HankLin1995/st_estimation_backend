from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.coordinates import models, schemas
from app.projects.models import Project

router = APIRouter(prefix="/api/coordinates", tags=["coordinates"])


@router.post("/", response_model=schemas.CoordinateResponse, status_code=201)
def create_coordinate(coordinate: schemas.CoordinateCreate, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.project_id == coordinate.project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    new_coordinate = models.Coordinate(**coordinate.model_dump())
    db.add(new_coordinate)
    db.commit()
    db.refresh(new_coordinate)
    return new_coordinate


@router.get("/project/{project_id}", response_model=List[schemas.CoordinateResponse])
def get_project_coordinates(project_id: str, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.project_id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    coordinates = db.query(models.Coordinate).filter(
        models.Coordinate.project_id == project_id
    ).order_by(models.Coordinate.order).all()
    return coordinates


@router.get("/{coordinate_id}", response_model=schemas.CoordinateResponse)
def get_coordinate(coordinate_id: int, db: Session = Depends(get_db)):
    coordinate = db.query(models.Coordinate).filter(
        models.Coordinate.id == coordinate_id
    ).first()
    if not coordinate:
        raise HTTPException(status_code=404, detail="Coordinate not found")
    return coordinate


@router.put("/{coordinate_id}", response_model=schemas.CoordinateResponse)
def update_coordinate(
    coordinate_id: int,
    coordinate_update: schemas.CoordinateUpdate,
    db: Session = Depends(get_db)
):
    coordinate = db.query(models.Coordinate).filter(
        models.Coordinate.id == coordinate_id
    ).first()
    if not coordinate:
        raise HTTPException(status_code=404, detail="Coordinate not found")
    
    update_data = coordinate_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(coordinate, key, value)
    
    db.commit()
    db.refresh(coordinate)
    return coordinate


@router.delete("/{coordinate_id}", status_code=204)
def delete_coordinate(coordinate_id: int, db: Session = Depends(get_db)):
    coordinate = db.query(models.Coordinate).filter(
        models.Coordinate.id == coordinate_id
    ).first()
    if not coordinate:
        raise HTTPException(status_code=404, detail="Coordinate not found")
    
    db.delete(coordinate)
    db.commit()
    return None
