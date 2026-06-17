from fastapi import FastAPI

from app.api.routes.employees import router as employees_router

app = FastAPI(
    title="Employee API",
    description="A strict and validated employee API",
    version="1.0.0",
)


@app.get("/")
def get_root() -> dict[str, str]:
    return {"message": "API is live"}


@app.get("/health")
def get_health() -> dict[str, str]:
    return {"message": "API is healthy"}


app.include_router(employees_router)
