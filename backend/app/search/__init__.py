"""Search engine registry."""
from .base import BaseSearchEngine
from .duckduckgo import DuckDuckGoEngine
from .brave import BraveEngine

ENGINES: dict[str, BaseSearchEngine] = {
    "duckduckgo": DuckDuckGoEngine(),
    "brave": BraveEngine(),
}


def get_engine(name: str) -> BaseSearchEngine | None:
    return ENGINES.get(name)
