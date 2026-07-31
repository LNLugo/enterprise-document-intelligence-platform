from pathlib import Path

from app.documents.models import DocumentInfo


class DocumentService:
    """Service for indexed documents."""

    @staticmethod
    def list_documents() -> list[DocumentInfo]:
        raw_dir = Path("data/raw")

        documents = []

        if not raw_dir.exists():
            return documents

        for pdf in raw_dir.glob("*.pdf"):
            documents.append(
                DocumentInfo(
                    name=pdf.name,
                    pages=0,
                    chunks=0,
                    indexed=True,
                )
            )

        return documents