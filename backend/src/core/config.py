from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Database settings - using Neon PostgreSQL as required
    database_url: str = "postgresql://user:password@localhost:5432/todo_db"

    # Better Auth settings - for JWT verification
    better_auth_secret: str = ""
    better_auth_url: str = ""

    # JWT settings (for fallback/local auth if needed)
    secret_key: str = "your-super-secret-key-change-this-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Cohere API key for AI functionality
    cohere_api_key: str = ""

    # CORS settings
    cors_origins: list = ["*"]

    # Environment
    environment: str = "development"

    # Database pool settings
    db_pool_size: int = 20
    db_pool_max_overflow: int = 0

    class Config:
        env_file = ".env"


settings = Settings()