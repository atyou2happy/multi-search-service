"""API routes."""
import logging

from fastapi import APIRouter, Query

from ..models.schemas import SearchResponse, HistoryResponse, HealthResponse
from ..services import cache, aggregator
from ..config import settings

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/search", response_model=SearchResponse)
async def search(
    q: str = Query(..., min_length=1, max_length=500, description="Search query"),
    engines: str | None = Query(None, description="Comma-separated engines: duckduckgo,brave"),
    max_results: int = Query(20, ge=1, le=50),
):
    """Search across multiple engines."""
    engine_list = engines.split(",") if engines else None

    # Check cache
    cached = await cache.get_cached(q)
    if cached:
        cached["cached"] = True
        return SearchResponse(**cached)

    # Search
    result = await aggregator.aggregate_search(q, engines=engine_list, max_results=max_results)

    # Cache + history
    await cache.set_cached(q, result.model_dump())
    await cache.add_history(q, result.total)

    return result


@router.get("/history", response_model=HistoryResponse)
async def history(limit: int = Query(20, ge=1, le=100)):
    """Get search history."""
    items = await cache.get_history(limit)
    return HistoryResponse(total=len(items), items=items)


@router.get("/health", response_model=HealthResponse)
async def health():
    """Health check."""
    redis_status = await cache.check_redis()
    from ..services.search_engines import get_engines
    engines = [e.name for e in get_engines()]
    return HealthResponse(
        status="ok" if redis_status == "ok" else "degraded",
        redis=redis_status,
        engines=engines,
    )
