"""Search engine base class."""
from abc import ABC, abstractmethod
from ..models import SearchResult


class BaseSearchEngine(ABC):
    @abstractmethod
    async def search(self, query: str, limit: int = 10) -> list[SearchResult]:
        """Search and return results."""
        ...

    @property
    @abstractmethod
    def name(self) -> str:
        """Engine identifier."""
        ...
