from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    EDIP Application Configuration
    """

    # ===========================
    # OpenAI
    # ===========================

    openai_api_key: str
    chat_model: str = "gpt-5"

    # ===========================
    # Embeddings
    # ===========================

    embedding_model: str = "text-embedding-3-small"

    # ===========================
    # Chunking
    # ===========================

    chunk_size: int = 1000
    chunk_overlap: int = 200

    # ===========================
    # Vector Database
    # ===========================

    vector_db_path: str = "./data/chroma"
    collection_name: str = "edip"

    # ===========================
    # Retrieval
    # ===========================

    top_k: int = 5

    # ===========================
    # Application
    # ===========================

    app_name: str = "Enterprise Document Intelligence Platform"
    version: str = "0.8.0"
    debug: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()