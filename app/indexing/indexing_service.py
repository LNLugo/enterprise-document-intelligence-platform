from pathlib import Path
from time import perf_counter

from app.domain.index_result import IndexResult


class IndexingService:
    """
    Coordinates the complete document indexing workflow.

    Responsibilities

    1. Load document
    2. Chunk document
    3. Generate embeddings
    4. Persist vectors
    5. Return indexing statistics
    """

    def __init__(
        self,
        loader,
        chunker,
        embedding_service,
        vector_store,
    ):
        self.loader = loader
        self.chunker = chunker
        self.embedding_service = embedding_service
        self.vector_store = vector_store

    def index_document(self, path: str) -> IndexResult:

        start = perf_counter()

        document = self.loader.load(path)

        chunks = self.chunker.chunk(document)

        embeddings = self.embedding_service.embed(chunks)

        self.vector_store.add(embeddings)

        elapsed = perf_counter() - start

        return IndexResult(
            document_name=document.name,
            pages=document.page_count,
            chunks=len(chunks),
            embeddings=len(embeddings),
            duration_seconds=elapsed,
            success=True,
        )
   
   
   
   
   
   