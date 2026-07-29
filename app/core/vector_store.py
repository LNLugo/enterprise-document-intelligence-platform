from abc import ABC, abstractmethod

from app.domain.embedding import Embedding


class VectorStore(ABC):

    @abstractmethod
    def add(self, embeddings: list[Embedding]) -> None:
        """Persist embeddings."""
        pass

    @abstractmethod
    def search(self, query: str, k: int = 5):
        """Retrieve similar embeddings."""
        pass