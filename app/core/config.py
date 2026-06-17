from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Employee API"
    debug: bool = False
    database_url: str = "sqlite:///./employee.db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="EMPLOYEE_API_",
    )


settings = Settings()
