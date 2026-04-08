"""Search aggregation logic."""
import asyncio
import time
from urllib.parse import urlparse

from .models import SearchResult
from .search import ENGINES
from .cache import get_cached, set_cache, add_history
from .config import settings


def _normalize_url(url: str) -> str:
    """Normalize URL for dedup: strip trailing slash, lowercase domain."""
    try:
        parsed = urlparse(url)
        path = parsed.path.rstrip("/")
        return f"{parsed.scheme}://{parsed.netloc.lower()}{path}"
    except Exception:
        return url.lower()


def _deduplicate(results: list[SearchResult]) -> list[SearchResult]:
    """Deduplicate by normalized URL, keeping highest-scored."""
    seen: dict[str, SearchResult] = {}
    for r in results:
        key = _normalize_url(r.url)
        if key not in seen:
            seen[key] = r
        else:
            # If same URL from different engine, merge sources
            existing = seen[key]
            if existing.source != r.source:
                existing.source = f"{existing.source},{r.source}"
    return list(seen.values())


def _rank(results: list[SearchResult]) -> list[SearchResult]:
    """Rank by number of engine appearances, then original order."""
    return sorted(results, key=lambda r: -r.source.count(","))


async def search(query: str, engines: list[str] | None = None) -> dict:
    if not engines:
        engines = ["duckduckgo"]
    engines = [e for e in engines if e in ENGINES]

    if not engines:
        return {
            "query": query,
            "results": [],
            "total": 0,
            "cached": False,
            "elapsed_ms": 0,
        }

    # Check cache
    cached = await get_cached(query, engines)
    if cached is not None:
        return {
            "query": query,
            "results": cached,
            "total": len(cached),
            "cached": True,
            "elapsed_ms": 0,
        }

    # Parallel search
    start = time.time()
    tasks = []
    for e in engines:
        engine = ENGINES[e]
        tasks.append(engine.search(query, limit=settings.max_results))

    all_results_raw = await asyncio.gather(*tasks, return_exceptions=True)

    # Collect results
    results: list[SearchResult] = []
    for r in all_results_raw:
        if isinstance(r, Exception):
            continue
        results.extend(r)

    # Deduplicate and rank
    results = _deduplicate(results)
    results = _rank(results)

    elapsed = int((time.time() - start) * 1000)

    # Cache
    results_dicts = [r.model_dump() for r in results]
    await set_cache(query, engines, results_dicts)
    add_history(query, len(results))

    return {
        "query": query,
        "results": results_dicts,
        "total": len(results),
        "cached": False,
        "elapsed_ms": elapsed,
    }
