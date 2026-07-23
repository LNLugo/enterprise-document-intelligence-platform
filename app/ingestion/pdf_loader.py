from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from loguru import logger


class PDFDocumentLoader:
    """
    Loads PDF documents into LangChain Document objects.
    """

    def load(self, file_path: str) -> list[Document]:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        logger.info(f"Loading PDF: {path.name}")

        loader = PyPDFLoader(str(path))

        documents = loader.load()

        logger.info(f"Loaded {len(documents)} pages")

        return documents