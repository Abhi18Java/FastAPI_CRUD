from sqlalchemy.orm import Session
import schemas
from entityes import employee
from fastapi import HTTPException

def create_employee(db:Session, emp: schemas.EmployeeCreate):
    new_emp = employee.Employee(name=emp.name, age=emp.age, department_id=emp.department_id)
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp

def get_employees(db:Session):
    return db.query(employee.Employee).all()

def get_employee(db: Session, emp_id: int):
    emp = db.query(employee.Employee).filter(employee.Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail=f"Employee with id {emp_id} not found")
    return emp