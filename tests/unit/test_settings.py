from app.config.settings import settings


def test_settings_loaded():
    assert settings.chat_model == "gpt-5"
    assert settings.embedding_model is not None
    assert settings.chunk_size > 0
    assert settings.chunk_overlap >= 0