from __future__ import annotations

from dataclasses import dataclass
import os


def _parse_cors_origins(origins: str) -> list[str]:
    return [origin.strip() for origin in origins.split(",") if origin.strip()]


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "EOEX-SOSX")
    env: str = os.getenv("ENV", "development")
    database_url: str = os.getenv(
        "DATABASE_URL", "postgresql+psycopg2://eoex:eoex@db:5432/eoex"
    )
    secret_key: str = os.getenv("SECRET_KEY", "change-me")
    access_token_expire_minutes: int = int(
        os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60")
    )
    algorithm: str = "HS256"
    cors_origins: str = os.getenv("CORS_ORIGINS", "http://localhost:5173")
    default_admin_email: str = os.getenv("DEFAULT_ADMIN_EMAIL", "admin@eoex.local")
    default_admin_password: str = os.getenv(
        "DEFAULT_ADMIN_PASSWORD", "ChangeMe123!"
    )

    def cors_origin_list(self) -> list[str]:
        return _parse_cors_origins(self.cors_origins)


settings = Settings()
