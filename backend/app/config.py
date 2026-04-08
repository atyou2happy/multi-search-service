"""Configuration management."""
import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    redis_url: str = "redis://localhost:6379"
    brave_api_key: str = ""
    cache_ttl: int = 3600
    max_results: int = 50
    search_timeout: int = 10

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
