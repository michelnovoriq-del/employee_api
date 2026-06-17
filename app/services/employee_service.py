from app.schemas.employee_schema import EmployeeInput, ValidatedEmployee


def process_employee(employee: EmployeeInput) -> ValidatedEmployee:
    return ValidatedEmployee(
        first=employee.name,
        last=employee.last,
        pay=employee.pay,
        email=f"{employee.name.lower()}.{employee.last.lower()}@company.com",
    )


def process_employee_batch(
    records: list[EmployeeInput],
) -> list[ValidatedEmployee]:
    return [process_employee(record) for record in records]
