from pydantic_settings import BaseSettings
from typing import ClassVar

class Settings(BaseSettings):
    PROJECT_NAME: str = "LLM Inference Gateway"
    VERSION: str = "0.1.0"
    API_V1_STR: str = "/v1"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Providers (Keys should be loaded from env)
    OPENAI_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None
    
    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
