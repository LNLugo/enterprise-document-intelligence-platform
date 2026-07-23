from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    openai_api_key: str

    model_name: str = "gpt-5"
    embedding_model: str = "text-embedding-3-large"
    vector_db: str = "chroma"

    chunk_size: int = 1000
    chunk_overlap: int = 200
    top_k: int = 5

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()