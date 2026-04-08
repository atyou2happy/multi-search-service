"""DuckDuckGo search engine adapter."""
import httpx
from bs4 import BeautifulSoup
from .base import BaseSearchEngine
from ..models import SearchResult
from ..config import settings


class DuckDuckGoEngine(BaseSearchEngine):
    @property
    def name(self) -> str:
        return "duckduckgo"

    async def search(self, query: str, limit: int = 10) -> list[SearchResult]:
        results = []
        async with httpx.AsyncClient(
            timeout=settings.search_timeout, follow_redirects=True
        ) as client:
            resp = await client.get(
                "https://html.duckduckgo.com/html/",
                params={"q": query},
                headers={
                    "User-Agent": "Mozilla/5.0 (compatible; MultiSearch/1.0)"
                },
            )
            if resp.status_code != 200:
                return results

            soup = BeautifulSoup(resp.text, "html.parser")
            for item in soup.select(".result"):
                title_el = item.select_one(".result__a")
                snippet_el = item.select_one(".result__snippet")
                if title_el:
                    results.append(
                        SearchResult(
                            title=title_el.get_text(strip=True),
                            url=title_el.get("href", ""),
                            snippet=(
                                snippet_el.get_text(strip=True)
                                if snippet_el
                                else ""
                            ),
                            source=self.name,
                        )
                    )
                if len(results) >= limit:
                    break
        return results
