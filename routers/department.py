from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import schemas, crud
from database import get_db
from typing import List
from crud.department import get_department, get_all_departments, create_department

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