from fastapi import APIRouter, Query

from app.schemas.employee_schema import EmployeeBatch, ValidatedEmployee
from app.services.employee_service import process_employee_batch

router = APIRouter(prefix="/employees", tags=["employees"])

mock_db = {
    1: {
        "first": "Ashley",
        "last": "Ndlovu",
        "pay": 60000,
        "email": "ashley.ndlovu@company.com",
    }
}


@router.get("/", response_model=list[ValidatedEmployee])
def get_employees(limit: int = Query(10, gt=0)) -> list[ValidatedEmployee]:
    return list(mock_db.values())[:limit]


@router.post("/validate", response_model=list[ValidatedEmployee])
def validate_employees(payload: EmployeeBatch) -> list[ValidatedEmployee]:
    return process_employee_batch(payload.records)
