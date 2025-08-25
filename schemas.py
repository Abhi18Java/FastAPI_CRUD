from pydantic import BaseModel
from typing import Optional, List

class DepartmentBase(BaseModel):
    name: str   #Defines every department must have a name

class DepartmentCreate(DepartmentBase):
    pass  #Same as Department Base, no additional fields

class DepartmentResponse(DepartmentBase): #Response model for Department
    id: int
    employees: List["EmployeeResponse"] = []

    class Config:
        orm_mode = True # Allows Pydantic to read data directly from SQLAlchemy models


# ---------------- Employee ----------------
class EmployeeBase(BaseModel):
    name: str
    age: int

class EmployeeCreate(EmployeeBase):
    department_id: int

class EmployeeResponse(EmployeeBase):
    id: int
    department: Optional[DepartmentBase]

    class Config:
        orm_mode = True