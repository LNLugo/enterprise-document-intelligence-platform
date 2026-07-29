from pathlib import Path
from time import perf_counter

from loguru import logger

from app.domain.index_result import IndexResult
from app.ingestion.pdf_loader import PDFDocumentLoader
from app.ingestion.chunker import DocumentChunker
from app.retrieval.vector_store import VectorStore


class IngestionPipeline:
    """
    Enterprise Document Intelligence Platform (EDIP)

    Ingestion Pipeline

    Workflow
    --------
        PDF
          ↓
        Load
          ↓
        Chunk
          ↓
        Embed
          ↓
        Store in Chroma
    """

    def __init__(self):
        self.loader = PDFDocumentLoader()
        self.chunker = DocumentChunker()
        self.vector_store = VectorStore()

    def ingest(self, pdf_path: str) -> IndexResult:
        start = perf_counter()

        pdf = Path(pdf_path)

        if not pdf.exists():
            raise FileNotFoundError(f"File not found: {pdf}")

        logger.info("=" * 60)
        logger.info(f"Starting ingestion: {pdf.name}")
        logger.info("=" * 60)

        #
        # Load PDF
        #
        documents = self.loader.load(pdf)

        logger.info(f"Loaded {len(documents)} pages")

        #
        # Chunk Documents
        #
        chunks = self.chunker.chunk(documents)

        logger.info(f"Created {len(chunks)} chunks")

        #
        # Generate embeddings + store vectors
        #
        logger.info("Indexing document into Chroma...")

        self.vector_store.add_documents(chunks)

        total_vectors = self.vector_store.count()

        duration = perf_counter() - start

        logger.success(
            f"Indexed {len(chunks)} chunks "
            f"(Collection now contains {total_vectors} vectors)"
        )

        logger.success(
            f"Ingestion completed in {duration:.2f} seconds"
        )

        return IndexResult(
            document_name=pdf.name,
            pages=len(documents),
            chunks=len(chunks),
            vectors=total_vectors,
            duration_seconds=duration,
            success=True,
        )