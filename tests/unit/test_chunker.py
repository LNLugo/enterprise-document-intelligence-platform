from app.ingestion.chunker import DocumentChunker
from app.ingestion.pdf_loader import PDFDocumentLoader


def test_chunker(sample_pdf):
    loader = PDFDocumentLoader()
    chunker = DocumentChunker()

    documents = loader.load(sample_pdf)

    chunks = chunker.chunk(documents)

    assert len(chunks) > len(documents)