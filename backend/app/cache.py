"""Redis cache layer."""
import json
import hashlib
from datetime import datetime

import redis

from .config import settings

redis_client = redis.from_url(settings.redis_url, decode_responses=True)

# Search history key
HISTORY_KEY = "search:history"
HISTORY_MAX = 100


def _cache_key(query: str, engines: list[str]) -> str:
    raw = f"search:{query}:{','.join(sorted(engines))}"
    return f"cache:{hashlib.md5(raw.encode()).hexdigest()}"


async def get_cached(query: str, engines: list[str]) -> list[dict] | None:
    key = _cache_key(query, engines)
    data = redis_client.get(key)
    if data:
        return json.loads(data)
    return None


async def set_cache(query: str, engines: list[str], results: list[dict]) -> None:
    key = _cache_key(query, engines)
    redis_client.setex(key, settings.cache_ttl, json.dumps(results))


def add_history(query: str, result_count: int) -> None:
    """Add search to history."""
    entry = json.dumps(
        {
            "query": query,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "result_count": result_count,
        }
    )
    redis_client.lpush(HISTORY_KEY, entry)
    redis_client.ltrim(HISTORY_KEY, 0, HISTORY_MAX - 1)


def get_history(limit: int = 20) -> list[dict]:
    """Get recent search history."""
    items = redis_client.lrange(HISTORY_KEY, 0, limit - 1)
    return [json.loads(item) for item in items]
