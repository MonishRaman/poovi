import logging

import httpx

from app.ai.embeddings.base import BaseEmbeddingProvider
from app.core.config import settings


logger = logging.getLogger(__name__)


class GeminiEmbeddingProvider(BaseEmbeddingProvider):

    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.model_name = settings.GEMINI_EMBEDDING_MODEL

    async def embed(
        self,
        text: str,
    ) -> list[float]:

        url = (
            f"https://generativelanguage.googleapis.com/"
            f"v1beta/models/{self.model_name}:embedContent"
        )

        headers = {
            "Content-Type": "application/json",
            "X-goog-api-key": self.api_key,
        }

        payload = {
    "model": f"models/{settings.GEMINI_EMBEDDING_MODEL}",
    "content": {
        "parts": [
            {
                "text": text
            }
        ]
    },
    "output_dimensionality": 768,
}

        logger.info(
            f"Generating embedding using Gemini model: {self.model_name}"
        )

        async with httpx.AsyncClient(
            timeout=settings.AI_TIMEOUT
        ) as client:

            response = await client.post(
                url,
                headers=headers,
                json=payload,
            )

        response.raise_for_status()

        data = response.json()

        if (
            "embedding" not in data
            or "values" not in data["embedding"]
        ):
            logger.error("Invalid embedding response from Gemini.")
            raise ValueError("Invalid embedding response.")

        embedding = data["embedding"]["values"]

        logger.info(
            f"Embedding generated successfully. "
            f"Dimensions: {len(embedding)}"
        )

        return embedding