from fastapi import FastAPI
from database import engine, Base
from routers import department, employee

Base.metadata.create_all(bind=engine)

app = FastAPI()

#Registring Routers
app.include_router(employee.router, prefix="/api/v1/employees", tags=["Employees"])
app.include_router(department.router, prefix="/api/v1/departments", tags=["Departments"])

@app.get("/")
def root():
    return {"message": "Welcome"}




