from langchain_openai import OpenAIEmbeddings
from app.config.settings import settings


class EmbeddingService:
    """
    Creates vector embeddings for documents.
    """

    def __init__(self):
        self.embeddings = OpenAIEmbeddings(
            model=settings.embedding_model,
            api_key=settings.openai_api_key,
        )

    @property
    def model(self) -> OpenAIEmbeddings:
        return self.embeddings