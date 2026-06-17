from fastapi import FastAPI, Query, HTTPException

from app.schemas.employee_schema import EmployeeBatch, ValidatedEmployee, EmployeeInput
from app.services.employee_service import process_employee_batch, process_employee

app = FastAPI(
    title="Employee API",
    description="A strict and validated employee API",
    version="1.0.0",
)

mock_db = {
    1: {
        "first": "Ashley",
        "last": "Ndlovu",
        "pay": 60000,
        "email": "ashley.ndlovu@company.com",
    }
}

@app.get("/")
def get_root() -> dict[str, str]:
    return {"message": "API is live"}

@app.get("/health")
def get_health() -> dict[str, str]:
    return {"message": "API is healthy"}

@app.get("/employees", response_model=list[ValidatedEmployee])
def get_employees(limit: int = Query(10, gt=0)) -> list[ValidatedEmployee]:
    # Fixed the slicing order and the return type
    employee_list = list(mock_db.values())[:limit]
    return employee_list

@app.get("/employees/{employee_id}", response_model=ValidatedEmployee)
def get_employee(employee_id: int) -> ValidatedEmployee:
    # Requires the HTTPException import at the top
    if employee_id not in mock_db:
        raise HTTPException(status_code=404, detail="Employee not found")
    return mock_db[employee_id]

@app.post('/employees', response_model=ValidatedEmployee)
def create_employees(payload: EmployeeInput) -> ValidatedEmployee:
    # Added the return statement
    return process_employee(payload)
    
@app.post("/employees/clean", response_model=list[ValidatedEmployee])
def clean_employees(payload: EmployeeBatch) -> list[ValidatedEmployee]:
    return process_employee_batch(payload.records)