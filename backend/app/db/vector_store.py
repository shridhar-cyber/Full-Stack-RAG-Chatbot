
from langchain_chroma import Chroma
from app.core.config import settings
from app.services.embeddings import OpenRouterEmbeddings


def get_vector_store() -> Chroma:
    """
    Initializes and returns the ChromaDB vector store.
    Uses custom OpenRouter embeddings.
    """
    embeddings = OpenRouterEmbeddings()

    return Chroma(
        collection_name="rag_documents",
        embedding_function=embeddings,
        persist_directory=settings.CHROMA_PERSIST_DIR
    )
