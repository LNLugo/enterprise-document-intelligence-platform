from langchain_chroma import Chroma

from app.config.settings import settings
from app.embeddings.embedding_service import EmbeddingService


class VectorStore:
    """
    Wrapper around ChromaDB.
    """

    def __init__(self):
        self.db = Chroma(
            collection_name=settings.collection_name,
            persist_directory=settings.vector_db_path,
            embedding_function=EmbeddingService().model,
        )

    def add_documents(self, documents):
        """
        Add documents to the vector store.
        """
        self.db.add_documents(documents)

    def similarity_search(self, query: str, k: int = 5):
        """
        Return documents with similarity scores.
        """
        return self.db.similarity_search_with_score(
            query=query,
            k=k,
        )

    def count(self):
        """
        Return the number of indexed vectors.
        """
        return self.db._collection.count()