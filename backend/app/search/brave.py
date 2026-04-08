"""Brave Search engine adapter."""
import httpx
from .base import BaseSearchEngine
from ..models import SearchResult
from ..config import settings


class BraveEngine(BaseSearchEngine):
    @property
    def name(self) -> str:
        return "brave"

    async def search(self, query: str, limit: int = 10) -> list[SearchResult]:
        if not settings.brave_api_key:
            return []

        results = []
        async with httpx.AsyncClient(timeout=settings.search_timeout) as client:
            resp = await client.get(
                "https://api.search.brave.com/res/v1/web/search",
                params={"q": query, "count": min(limit, 20)},
                headers={
                    "Accept": "application/json",
                    "Accept-Encoding": "gzip",
                    "X-Subscription-Token": settings.brave_api_key,
                },
            )
            if resp.status_code != 200:
                return results

            data = resp.json()
            for item in data.get("web", {}).get("results", []):
                results.append(
                    SearchResult(
                        title=item.get("title", ""),
                        url=item.get("url", ""),
                        snippet=item.get("description", ""),
                        source=self.name,
                    )
                )
                if len(results) >= limit:
                    break
        return results
