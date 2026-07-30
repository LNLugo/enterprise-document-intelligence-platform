from pathlib import Path

from .models import DocumentInfo


class DocumentService:

    def list_documents(self) -> list[DocumentInfo]:
        """
        Temporary implementation.

        Later this will query Chroma metadata.
        """

        docs = []

        data_dir = Path("data")

        if data_dir.exists():

            for pdf in data_dir.glob("*.pdf"):

                docs.append(
                    DocumentInfo(
                        name=pdf.name,
                        pages=0,
                        chunks=0,
                        indexed=True,
                    )
                )

        return docs