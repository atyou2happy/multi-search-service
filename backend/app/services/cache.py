"""Redis caching layer."""
import json
import hashlib
import logging
from typing import Optional

import redis.asyncio as redis

from ..config import settings

logger = logging.getLogger(__name__)

_redis: Optional[redis.Redis] = None


async def get_redis() -> redis.Redis:
    global _redis
    if _redis is None:
        _redis = redis.from_url(settings.redis_url, decode_responses=True)
    return _redis


async def close_redis():
    global _redis
    if _redis:
        await _redis.close()
        _redis = None


def _cache_key(query: str) -> str:
    return f"search:{hashlib.md5(query.encode()).hexdigest()}"


async def get_cached(query: str) -> Optional[dict]:
    try:
        r = await get_redis()
        data = await r.get(_cache_key(query))
        if data:
            return json.loads(data)
    except Exception as e:
        logger.warning(f"Cache read failed: {e}")
    return None


async def set_cached(query: str, results: dict):
    try:
        r = await get_redis()
        await r.setex(_cache_key(query), settings.cache_ttl, json.dumps(results, ensure_ascii=False))
    except Exception as e:
        logger.warning(f"Cache write failed: {e}")


async def add_history(query: str, result_count: int):
    try:
        r = await get_redis()
        import datetime
        item = json.dumps({
            "query": query,
            "timestamp": datetime.datetime.now().isoformat(),
            "result_count": result_count,
        }, ensure_ascii=False)
        await r.lpush("search:history", item)
        await r.ltrim("search:history", 0, 99)  # Keep last 100
    except Exception as e:
        logger.warning(f"History write failed: {e}")


async def get_history(limit: int = 20) -> list[dict]:
    try:
        r = await get_redis()
        items = await r.lrange("search:history", 0, limit - 1)
        return [json.loads(item) for item in items]
    except Exception as e:
        logger.warning(f"History read failed: {e}")
        return []


async def check_redis() -> str:
    try:
        r = await get_redis()
        await r.ping()
        return "ok"
    except Exception:
        return "unavailable"
