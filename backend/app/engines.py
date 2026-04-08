"""Search engine adapters."""
import httpx
from bs4 import BeautifulSoup


async def search_duckduckgo(query: str, max_results: int = 10) -> list[dict]:
    """Search via DuckDuckGo HTML (no API key needed)."""
    results = []
    async with httpx.AsyncClient(timeout=10, follow_redirects=True) as client:
        resp = await client.get(
            "https://html.duckduckgo.com/html/",
            params={"q": query},
            headers={"User-Agent": "Mozilla/5.0 (compatible; MultiSearch/1.0)"},
        )
        if resp.status_code != 200:
            return results
        soup = BeautifulSoup(resp.text, "html.parser")
        for item in soup.select(".result"):
            title_el = item.select_one(".result__a")
            snippet_el = item.select_one(".result__snippet")
            if title_el:
                results.append({
                    "engine": "duckduckgo",
                    "title": title_el.get_text(strip=True),
                    "url": title_el.get("href", ""),
                    "snippet": snippet_el.get_text(strip=True) if snippet_el else "",
                })
            if len(results) >= max_results:
                break
    return results


async def search_searxng(query: str, base_url: str = "https://search.sapti.me", max_results: int = 10) -> list[dict]:
    """Search via a public SearXNG instance (JSON API)."""
    results = []
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(
            f"{base_url}/search",
            params={"q": query, "format": "json"},
            headers={"User-Agent": "Mozilla/5.0 (compatible; MultiSearch/1.0)"},
        )
        if resp.status_code != 200:
            return results
        data = resp.json()
        for item in data.get("results", [])[:max_results]:
            results.append({
                "engine": "searxng",
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                "snippet": item.get("content", ""),
            })
    return results


# Registry
ENGINES = {
    "duckduckgo": search_duckduckgo,
    "searxng": search_searxng,
}
