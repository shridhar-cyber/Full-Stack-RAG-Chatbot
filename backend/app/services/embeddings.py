from typing import List
import requests
from app.core.config import settings


class OpenRouterEmbeddings:
    """Generate embeddings through the OpenRouter API using requests."""

    def __init__(self):
        self.api_url = "https://openrouter.ai/api/v1/embeddings"
        self.api_key = settings.OPENAI_API_KEY
        self.model = "openai/text-embedding-3-small"

    def _get_embeddings(self, texts: List[str]) -> List[List[float]]:
        response = requests.post(
            self.api_url,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": self.model,
                "input": texts
            },
            timeout=60
        )

        response.raise_for_status()
        data = response.json()["data"]
        data.sort(key=lambda item: item["index"])

        return [item["embedding"] for item in data]

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return self._get_embeddings(texts)

    def embed_query(self, text: str) -> List[float]:
        return self._get_embeddings([text])[0]
