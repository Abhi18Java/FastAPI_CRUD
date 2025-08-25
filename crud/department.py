from sqlalchemy.orm import Session
import schemas
from entityes import department
from fastapi import HTTPException

def create_department(db:Session, dept: schemas.DepartmentCreate):
    new_dept = department.Department(name=dept.name)
    db.add(new_dept)
    db.commit()
    db.refresh(new_dept)
    return new_dept

def get_all_departments(db:Session):
    return db.query(department.Department).all()

def get_department(db:Session, dept_id:int):
    dep = db.query(department.Department).filter(department.Department.id == dept_id).first()
    if not dep:
        raise HTTPException(status_code=404, detail="Department not found")
    return dep