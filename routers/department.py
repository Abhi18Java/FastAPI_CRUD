from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import schemas
from database import get_db
from typing import List
from crud import department as crud

router = APIRouter()

@router.post("/", response_model=schemas.DepartmentResponse)
def create_dep(dept: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    return crud.create_department(db, dept)

@router.get("/", response_model=List[schemas.DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    return crud.get_all_departments(db)

@router.get("/{dept_id}", response_model=schemas.DepartmentResponse)
def get_dep(dept_id: int, db: Session = Depends(get_db)):
    return crud.get_department(db, dept_id)