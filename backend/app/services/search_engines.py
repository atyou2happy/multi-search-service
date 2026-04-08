"""Search engine abstractions."""
import asyncio
import logging
from abc import ABC, abstractmethod
from typing import List

import httpx

from ..config import settings
from ..models.schemas import SearchResult

logger = logging.getLogger(__name__)


class BaseSearchEngine(ABC):
    name: str = "base"

    @abstractmethod
    async def search(self, query: str, max_results: int = 10) -> List[SearchResult]:
        ...


class DuckDuckGoEngine(BaseSearchEngine):
    name = "duckduckgo"

    async def search(self, query: str, max_results: int = 10) -> List[SearchResult]:
        """Search via DuckDuckGo HTML scraping (no API key needed)."""
        results = []
        try:
            async with httpx.AsyncClient(timeout=settings.search_timeout) as client:
                resp = await client.get(
                    "https://html.duckduckgo.com/html/",
                    params={"q": query, "kl": "cn-zh"},
                    headers={"User-Agent": "Mozilla/5.0 (compatible; MultiSearch/1.0)"},
                )
                resp.raise_for_status()
                # Parse HTML results
                from html.parser import HTMLParser

                class DDGParser(HTMLParser):
                    def __init__(self):
                        super().__init__()
                        self.results = []
                        self._in_result = False
                        self._in_title = False
                        self._in_snippet = False
                        self._current = {}
                        self._title_text = ""
                        self._snippet_text = ""
                        self._current_url = ""

                    def handle_starttag(self, tag, attrs):
                        attrs_dict = dict(attrs)
                        if tag == "a" and attrs_dict.get("class") == "result__a":
                            self._in_title = True
                            self._current_url = attrs_dict.get("href", "")
                            self._title_text = ""
                        elif tag == "a" and "result__snippet" in attrs_dict.get("class", ""):
                            self._in_snippet = True
                            self._snippet_text = ""

                    def handle_endtag(self, tag):
                        if tag == "a" and self._in_title:
                            self._in_title = False
                            self._current = {"url": self._current_url, "title": self._title_text.strip()}
                        elif tag == "a" and self._in_snippet:
                            self._in_snippet = False
                            if self._current:
                                self._current["snippet"] = self._snippet_text.strip()
                                self.results.append(self._current)
                                self._current = {}

                    def handle_data(self, data):
                        if self._in_title:
                            self._title_text += data
                        elif self._in_snippet:
                            self._snippet_text += data

                parser = DDGParser()
                parser.feed(resp.text)
                for i, r in enumerate(parser.results[:max_results]):
                    results.append(SearchResult(
                        title=r.get("title", ""),
                        url=r.get("url", ""),
                        snippet=r.get("snippet", ""),
                        engine=self.name,
                        rank=i + 1,
                    ))
        except Exception as e:
            logger.error(f"DuckDuckGo search failed: {e}")
        return results


class BraveEngine(BaseSearchEngine):
    name = "brave"

    async def search(self, query: str, max_results: int = 10) -> List[SearchResult]:
        """Search via Brave Search API."""
        if not settings.brave_api_key:
            logger.warning("Brave API key not configured, skipping")
            return []
        results = []
        try:
            async with httpx.AsyncClient(timeout=settings.search_timeout) as client:
                resp = await client.get(
                    "https://api.search.brave.com/res/v1/web/search",
                    params={"q": query, "count": min(max_results, 20)},
                    headers={
                        "Accept": "application/json",
                        "Accept-Encoding": "gzip",
                        "X-Subscription-Token": settings.brave_api_key,
                    },
                )
                resp.raise_for_status()
                data = resp.json()
                web_results = data.get("web", {}).get("results", [])
                for i, r in enumerate(web_results[:max_results]):
                    results.append(SearchResult(
                        title=r.get("title", ""),
                        url=r.get("url", ""),
                        snippet=r.get("description", ""),
                        engine=self.name,
                        rank=i + 1,
                    ))
        except Exception as e:
            logger.error(f"Brave search failed: {e}")
        return results


def get_engines(names: list[str] | None = None) -> List[BaseSearchEngine]:
    """Get search engine instances by name."""
    available = {
        "duckduckgo": DuckDuckGoEngine,
        "brave": BraveEngine,
    }
    if names is None:
        return [cls() for cls in available.values()]
    return [available[n]() for n in names if n in available]
