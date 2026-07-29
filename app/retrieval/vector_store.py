from langchain_chroma import Chroma

from app.config.settings import settings
from app.embeddings.embedding_service import EmbeddingService


class VectorStore:
    """
    Chroma vector database wrapper.
    """

    def __init__(self):
        self.db = Chroma(
            collection_name=settings.collection_name,
            persist_directory=settings.vector_db_path,
            embedding_function=EmbeddingService().model,
        )

    def add_documents(self, documents):
        self.db.add_documents(documents)

    def similarity_search(self, query: str, k: int = 5):
        return self.db.similarity_search(query, k=k)

    def count(self):
        return self.db._collection.count()