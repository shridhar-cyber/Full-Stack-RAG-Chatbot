
import os
from pydantic_settings import BaseSettings

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

class Settings(BaseSettings):
    PROJECT_NAME: str = "Production RAG API"
    OPENAI_API_KEY: str = ""
    CHROMA_PERSIST_DIR: str = os.path.join(BASE_DIR, "chroma_data")
    CHUNK_SIZE: int = 512
    CHUNK_OVERLAP: int = 64

    class Config:
        env_file = os.path.join(BASE_DIR, ".env")
        env_file_encoding = "utf-8"

settings = Settings()
