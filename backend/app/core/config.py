from functools import lru_cache
from pathlib import Path
from pydantic import BaseSettings, SettingsConfigDist
from pydantic import field_validator


class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Careers System"
    PROJECT_VERSION: str = "0.1.0"
    API_PREFIX: str = "/api"
    SECRET_KEY: str
    DEBUG: bool = False
    DATABASE_URL: str
    
    
    model_config = SettingsConfigDist(
        env_file=Path(__file__).parent.parent.parent / ".env", 
        env_file_encoding="utf-8"
    )
    


