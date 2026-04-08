"""Pydantic models for API request/response."""
from pydantic import BaseModel, Field
from typing import Optional


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=500)
    engines: Optional[list[str]] = Field(default=None, description="Engines to use: duckduckgo, brave")
    max_results: Optional[int] = Field(default=None, ge=1, le=50)


class SearchResult(BaseModel):
    title: str
    url: str
    snippet: str
    engine: str
    rank: int


class SearchResponse(BaseModel):
    query: str
    total: int
    cached: bool
    results: list[SearchResult]


class HistoryItem(BaseModel):
    query: str
    timestamp: str
    result_count: int


class HistoryResponse(BaseModel):
    total: int
    items: list[HistoryItem]


class HealthResponse(BaseModel):
    status: str
    redis: str
    engines: list[str]
