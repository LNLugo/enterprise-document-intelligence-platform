from pathlib import Path

from langchain_core.documents import Document

from app.ingestion.pdf_loader import PDFDocumentLoader


class IngestionPipeline:
    """
    Coordinates the document ingestion workflow.
    """

    def __init__(self):
        self.loader = PDFDocumentLoader()

    def ingest(self, pdf_path: str | Path) -> list[Document]:
        documents = self.loader.load(pdf_path)

        return documents