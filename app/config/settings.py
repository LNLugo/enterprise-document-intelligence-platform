from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Central application configuration.
    """

    # OpenAI
    openai_api_key: str
    chat_model: str = "gpt-5"
    embedding_model: str = "text-embedding-3-small"

    # Chunking
    chunk_size: int = 1000
    chunk_overlap: int = 200

    # Retrieval
    top_k: int = 5

    # Vector Store
    vector_db: str = "chroma"
    vector_db_path: str = "./data/chroma"
    collection_name: str = "employee_handbook"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()