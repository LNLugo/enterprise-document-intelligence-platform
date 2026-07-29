from abc import ABC, abstractmethod

from app.domain.document import Document


class DocumentLoader(ABC):

    @abstractmethod
    def load(self, source: str) -> Document:
        """Load a document from a source."""
        pass