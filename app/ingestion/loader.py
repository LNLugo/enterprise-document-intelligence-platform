from abc import ABC, abstractmethod

from app.models.document import EDIPDocument


class DocumentLoader(ABC):
    """Abstract base class for document loaders."""

    @abstractmethod
    def load(self, path: str) -> list[EDIPDocument]:
        """Load a document."""
        ...