from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"message": "API is healthy"}


def test_list_employees() -> None:
    response = client.get("/employees")

    assert response.status_code == 200
    assert response.json() == [
        {
            "first": "Ashley",
            "last": "Ndlovu",
            "pay": 60000,
            "email": "ashley.ndlovu@company.com",
        }
    ]


def test_validate_employee_batch() -> None:
    response = client.post(
        "/employees/validate",
        json={
            "records": [
                {
                    "name": "  ada ",
                    "last": " lovelace ",
                    "pay": 60000,
                }
            ]
        },
    )

    assert response.status_code == 200
    assert response.json() == [
        {
            "first": "Ada",
            "last": "Lovelace",
            "pay": 60000,
            "email": "ada.lovelace@company.com",
        }
    ]
