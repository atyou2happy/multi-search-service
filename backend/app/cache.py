"""Cache layer using Redis."""
import json
import hashlib
import redis
from .config import REDIS_URL, CACHE_TTL

redis_client = redis.from_url(REDIS_URL, decode_responses=True)


def _cache_key(query: str, engines: list[str]) -> str:
    raw = f"search:{query}:{','.join(sorted(engines))}"
    return hashlib.md5(raw.encode()).hexdigest()


async def get_cached(query: str, engines: list[str]) -> list[dict] | None:
    key = _cache_key(query, engines)
    data = redis_client.get(key)
    if data:
        return json.loads(data)
    return None


async def set_cache(query: str, engines: list[str], results: list[dict]) -> None:
    key = _cache_key(query, engines)
    redis_client.setex(key, CACHE_TTL, json.dumps(results))
