from abc import ABC, abstractmethod

from app.domain.chunk import Chunk
from app.domain.document import Document


class TextChunker(ABC):

    @abstractmethod
    def chunk(self, document: Document) -> list[Chunk]:
        """Split a document into semantic chunks."""
        pass