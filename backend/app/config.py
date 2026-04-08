"""Application configuration."""
import os
from dataclasses import dataclass


@dataclass
class Settings:
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    brave_api_key: str = os.getenv("BRAVE_API_KEY", "")
    cache_ttl: int = int(os.getenv("CACHE_TTL", "3600"))
    max_results: int = int(os.getenv("MAX_RESULTS", "50"))
    search_timeout: int = int(os.getenv("SEARCH_TIMEOUT", "10"))


settings = Settings()
