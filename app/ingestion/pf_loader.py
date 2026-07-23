from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from loguru import logger


class PDFDocumentLoader:
    """
    Loads PDF documents into LangChain Document objects.
    """

    def load(self, pdf_path: str | Path) -> list[Document]:
        path = Path(pdf_path)

        if not path.exists():
            raise FileNotFoundError(f"PDF not found: {path}")

        logger.info(f"Loading PDF: {path}")

        loader = PyPDFLoader(str(path))
        documents = loader.load()

        logger.info(f"Loaded {len(documents)} pages")

        return documents