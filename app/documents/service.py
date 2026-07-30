from pathlib import Path
from app.config.paths import RAW_DATA_DIR
from app.documents.models import DocumentInfo

RAW_DATA_DIR = Path("data/raw")


class DocumentService:

    def list_documents(self):

        documents = []

        if RAW_DATA_DIR.exists():

            for pdf in RAW_DATA_DIR.glob("*.pdf"):

                documents.append(
                    DocumentInfo(
                        name=pdf.name,
                        pages=0,
                        chunks=0,
                        indexed=True,
                    )
                )

        return documents