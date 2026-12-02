from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[1]
ENV_FILE = BASE_DIR / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "PulseFit API"
    environment: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    database_url: str = "mysql+aiomysql://fitness:change-me-fitness@localhost:3306/fitness_web"

    jwt_secret: SecretStr = SecretStr("replace-this-with-a-long-random-secret")
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = Field(default=10080, gt=0)

    openai_api_key: SecretStr = SecretStr("")
    openai_model: str = "deepseek-chat"
    openai_base_url: str | None = "https://api.deepseek.com/v1"
    llm_temperature: float = Field(default=0.4, ge=0, le=1)
    llm_timeout_seconds: int = Field(default=30, gt=0)

    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    @property
    def is_development(self) -> bool:
        return self.environment.lower() in {"dev", "development", "local"}

    @property
    def jwt_secret_value(self) -> str:
        return self.jwt_secret.get_secret_value()

    @property
    def openai_api_key_value(self) -> str:
        return self.openai_api_key.get_secret_value()

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


settings = Settings()
