"""API routes."""
from fastapi import APIRouter, Query

from .aggregator import search
from .cache import get_history
from .search import ENGINES

router = APIRouter(prefix="/api")


@router.get("/search")
async def search_endpoint(
    q: str = Query(..., min_length=1, description="Search query"),
    engines: str = Query("duckduckgo", description="Comma-separated engine names"),
):
    engine_list = [e.strip() for e in engines.split(",") if e.strip()]
    return await search(q, engine_list)


@router.get("/history")
async def history_endpoint(limit: int = Query(20, ge=1, le=100)):
    return {"history": get_history(limit)}


@router.get("/engines")
async def list_engines():
    return {"engines": list(ENGINES.keys())}
