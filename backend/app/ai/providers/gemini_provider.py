import logging
import httpx

from app.ai.providers.base import BaseAIProvider
from app.core.config import settings

logger = logging.getLogger(__name__)


class GeminiProvider(BaseAIProvider):

    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.model = settings.GEMINI_MODEL

        self.url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self.model}:generateContent"
        )

    @property
    def model_name(self) -> str:
        return self.model

    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:

        logger.info(f"Sending request to Gemini ({self.model})")

        headers = {
            "Content-Type": "application/json",
            "X-goog-api-key": self.api_key or "",
        }

        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": f"{system_prompt}\n\n{user_prompt}"
                        }
                    ]
                }
            ]
        }

        async with httpx.AsyncClient(timeout=settings.AI_TIMEOUT) as client:

            response = await client.post(
                self.url,
                headers=headers,
                json=payload,
            )

        response.raise_for_status()

        data = response.json()

        logger.info("Gemini response received successfully")

        return data["candidates"][0]["content"]["parts"][0]["text"]

    async def generate_embedding(
        self,
        text: str,
    ) -> list[float]:

        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{settings.GEMINI_EMBEDDING_MODEL}:embedContent"
        )

        headers = {
            "Content-Type": "application/json",
            "X-goog-api-key": self.api_key or "",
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

        return data["embedding"]["values"]