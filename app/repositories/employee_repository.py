from app.schemas.employee_schema import EmployeeCreate, EmployeeRead

_employees: dict[int, EmployeeRead] = {}
_next_employee_id = 1


def list_all() -> list[EmployeeRead]:
    return list(_employees.values())


def get_by_id(employee_id: int) -> EmployeeRead | None:
    return _employees.get(employee_id)


def create(payload: EmployeeCreate) -> EmployeeRead:
    global _next_employee_id

    employee = EmployeeRead(id=_next_employee_id, **payload.model_dump())
    _employees[_next_employee_id] = employee
    _next_employee_id += 1
    return employee
