from app.ingestion.chunker import DocumentChunker
from app.ingestion.pdf_loader import PDFDocumentLoader

class IngestionPipeline:

    def __init__(self):
        self.loader = PDFDocumentLoader()
        self.chunker = DocumentChunker()