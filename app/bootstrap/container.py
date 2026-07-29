from app.ingestion.pdf_loader import PDFDocumentLoader
from app.ingestion.chunker import DocumentChunker
from app.embeddings.embedding_service import EmbeddingService 
from app.retrieval.vector_store import ChromaVectorStore

from app.indexing.indexing_service import IndexingService


class ApplicationContainer:

    def __init__(self):

        self.loader = PDFDocumentLoader()

        self.chunker = DocumentChunker()

        self.embedding_service = EmbeddingService()

        self.vector_store = ChromaVectorStore()

        self.indexing_service = IndexingService(
            loader=self.loader,
            chunker=self.chunker,
            embedding_service=self.embedding_service,
            vector_store=self.vector_store,
        )