from app.embeddings.embedding_service import EmbeddingService


def test_embedding_service():
    service = EmbeddingService()

    assert service.client is not None