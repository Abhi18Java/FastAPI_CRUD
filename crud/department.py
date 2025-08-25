from sqlalchemy.orm import Session
import schemas
from entityes import department
from fastapi import HTTPException

def create_department(db:Session, dept: schemas.DepartmentCreate):
    try:
        new_dept = department.Department(name=dept.name)
        db.add(new_dept)
        db.commit()
        db.refresh(new_dept)
        return new_dept
    except Exception as e:
        db.rollback()  #Rollback transaction in case of error
        raise HTTPException(status_code=400, detail=f"Failed to create department: {str(e)}")
    
def get_all_departments(db:Session):
    try:
        return db.query(department.Department).all()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to retrieve departments: {str(e)}")

def get_department(db:Session, dept_id:int):
    try:
        dep = db.query(department.Department).filter(department.Department.id == dept_id).first()
        if not dep:
            raise HTTPException(status_code=404, detail="Department not found")
        return dep
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to retrieve department: {str(e)}")