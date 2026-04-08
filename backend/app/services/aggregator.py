"""Search aggregation: parallel query, dedup, rank."""
import asyncio
import logging
from typing import List
from urllib.parse import urlparse

from ..models.schemas import SearchResult, SearchResponse
from .search_engines import get_engines

logger = logging.getLogger(__name__)


def _normalize_url(url: str) -> str:
    """Normalize URL for dedup: strip trailing slash, fragment, www."""
    parsed = urlparse(url.lower().rstrip("/"))
    host = parsed.hostname or ""
    if host.startswith("www."):
        host = host[4:]
    return f"{host}{parsed.path}"


def dedup_results(all_results: List[SearchResult]) -> List[SearchResult]:
    """Remove duplicate URLs, keeping highest-ranked result."""
    seen = {}
    for r in all_results:
        key = _normalize_url(r.url)
        if key not in seen:
            seen[key] = r
        else:
            # Merge: keep better snippet
            existing = seen[key]
            if len(r.snippet) > len(existing.snippet):
                existing.snippet = r.snippet
            # Track which engines found it
            if not hasattr(existing, "_engines"):
                existing._engines = {existing.engine}
            existing._engines.add(r.engine)
    results = list(seen.values())
    # Mark multi-engine results
    for r in results:
        if hasattr(r, "_engines") and len(r._engines) > 1:
            r.snippet = f"[{'+'.join(sorted(r._engines))}] {r.snippet}"
    return results


def rank_results(results: List[SearchResult]) -> List[SearchResult]:
    """Simple ranking: lower rank = better. Multi-engine results boosted."""
    def score(r: SearchResult) -> float:
        s = r.rank
        if hasattr(r, "_engines"):
            s -= len(r._engines)  # Boost multi-engine results
        return s
    results.sort(key=score)
    # Re-rank
    for i, r in enumerate(results):
        r.rank = i + 1
    return results


async def aggregate_search(query: str, engines: list[str] | None = None, max_results: int = 50) -> SearchResponse:
    """Search multiple engines in parallel, aggregate and rank."""
    engine_instances = get_engines(engines)
    tasks = [e.search(query, max_results=max_results) for e in engine_instances]
    results_list = await asyncio.gather(*tasks, return_exceptions=True)

    all_results = []
    for r in results_list:
        if isinstance(r, Exception):
            logger.error(f"Engine error: {r}")
            continue
        all_results.extend(r)

    all_results = dedup_results(all_results)
    all_results = rank_results(all_results)
    all_results = all_results[:max_results]

    return SearchResponse(
        query=query,
        total=len(all_results),
        cached=False,
        results=all_results,
    )
