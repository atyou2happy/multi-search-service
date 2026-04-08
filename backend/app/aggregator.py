"""Search aggregation logic."""
import asyncio
import time
from .engines import ENGINES
from .cache import get_cached, set_cache


async def search(query: str, engines: list[str] | None = None) -> dict:
    if not engines:
        engines = ["duckduckgo"]
    engines = [e for e in engines if e in ENGINES]

    # Check cache
    cached = await get_cached(query, engines)
    if cached is not None:
        return {"query": query, "results": cached, "cached": True, "took_ms": 0}

    start = time.time()
    tasks = [ENGINES[e](query) for e in engines]
    all_results_raw = await asyncio.gather(*tasks, return_exceptions=True)

    results = []
    for i, r in enumerate(all_results_raw):
        if isinstance(r, Exception):
            results.append({"engine": engines[i], "error": str(r)})
        else:
            results.extend(r)

    took = int((time.time() - start) * 1000)
    await set_cache(query, engines, results)

    return {"query": query, "results": results, "cached": False, "took_ms": took}
