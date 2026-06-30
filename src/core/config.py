import os
from typing import Any

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    jwt_secret: str = ""
    tz: str = "America/Sao_Paulo"
    jwt_algorithm: str = "HS256"
    db_echo: bool = False
    database_url: str = ""
    access_token_expire_minutes: int = 30

    project_name: str = "My FastAPI App"
    environment: str = "development"

    class Config:
        env_file = ".env"


settings = Settings()


os.environ["TZ"] = os.getenv("TZ", "America/Sao_Paulo")

app_config: dict[str, Any] = {
    "title": "Calculadora PJ",
    "version": "0.0.0",
    "summary": "Calculadora que orienta a pessoa jurídica em contraste com o CLT.",
}
