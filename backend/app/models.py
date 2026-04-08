"""Pydantic models."""
from pydantic import BaseModel


class SearchResult(BaseModel):
    title: str
    url: str
    snippet: str = ""
    source: str  # duckduckgo | brave


class SearchResponse(BaseModel):
    query: str
    results: list[SearchResult]
    total: int
    cached: bool
    elapsed_ms: int


class HistoryItem(BaseModel):
    query: str
    timestamp: str
    result_count: int
