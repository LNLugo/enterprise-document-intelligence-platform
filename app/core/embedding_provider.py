from abc import ABC, abstractmethod

from app.domain.embedding import Embedding
from app.domain.chunk import Chunk


class EmbeddingProvider(ABC):

    @abstractmethod
    def embed(self, chunks: list[Chunk]) -> list[Embedding]:
        """Generate embeddings for document chunks."""
        pass