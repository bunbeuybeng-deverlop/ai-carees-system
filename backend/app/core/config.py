from functools import lru_cache
from pathlib import Path
from pydantic import BaseSettings, SettingsConfigDist
from pydantic import field_validator


class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Careers System"
    PROJECT_VERSION: str = "0.1.0"
    API_PREFIX: str = "/api"
    DB_SCHEMA : str = "ai_careers_system"
    SECRET_KEY: str
    DEBUG: bool = True
    DATABASE_URL: str 
    ACCESS_TOKEN_EXPRIRE_MINUTE: int = 15
    TOP_N_DEFAULT: int = 10
    
    model_config = SettingsConfigDist(
        env_file=Path(__file__).parent.parent.parent / ".env", 
        env_file_encoding="utf-8"
    )

    @field_validator("DATABASE_URL")
    @classmethod
    def normalize_database_url(cls, value: str) -> str:
        default_url = "postgresql+psycopg2://postgres:123@localhost:5432/CareesDB-app"
        cleaned = value.strip()

        if not cleaned:
            return default_url

        # លុប prefix ស្ទួន
        for prefix in ("postgresql://", "postgresql+psycopg2://"):
            doubled = prefix + "postgresql+psycopg2://"
            if cleaned.startswith(doubled):
                cleaned = cleaned[len(prefix):]

        # បំប្លែង postgresql:// ទៅ postgresql+psycopg2://
        if cleaned.startswith("postgresql://"):
            cleaned = cleaned.replace("postgresql://", "postgresql+psycopg2://", 1)

        return cleaned
    
    
@lru_cache
def get_settings() ->Settings:
    return Settings()

Settings = get_settings()

