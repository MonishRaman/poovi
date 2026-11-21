import logging
import json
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

        models_to_try = [self.model]
        fallback_model = "gemini-flash-lite-latest"
        if fallback_model not in models_to_try:
            models_to_try.append(fallback_model)

        last_error = None
        async with httpx.AsyncClient(timeout=settings.AI_TIMEOUT) as client:
            for model_name in models_to_try:
                url = (
                    f"https://generativelanguage.googleapis.com/v1beta/models/"
                    f"{model_name}:generateContent"
                )
                logger.info(f"Sending request to Gemini ({model_name})")

                try:
                    response = await client.post(
                        url,
                        headers=headers,
                        json=payload,
                    )

                    if response.status_code in (429, 503) and model_name != models_to_try[-1]:
                        logger.warning(
                            f"Gemini {model_name} returned status {response.status_code}. Attempting fallback to {models_to_try[-1]}..."
                        )
                        continue

                    response.raise_for_status()
                    data = response.json()
                    logger.info(f"Gemini ({model_name}) response received successfully")
                    return data["candidates"][0]["content"]["parts"][0]["text"]

                except httpx.HTTPStatusError as exc:
                    last_error = exc
                    if exc.response.status_code in (429, 503) and model_name != models_to_try[-1]:
                        logger.warning(
                            f"Gemini ({model_name}) error {exc.response.status_code}. Falling back to next model..."
                        )
                        continue
                    raise

        if last_error:
            raise last_error

    async def generate_stream(
        self,
        system_prompt: str,
        user_prompt: str,
    ):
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

        models_to_try = [self.model, "gemini-flash-lite-latest"]
        async with httpx.AsyncClient(timeout=settings.AI_TIMEOUT) as client:
            for model_name in models_to_try:
                url = (
                    f"https://generativelanguage.googleapis.com/v1beta/models/"
                    f"{model_name}:streamGenerateContent?alt=sse"
                )
                try:
                    async with client.stream("POST", url, headers=headers, json=payload) as response:
                        if response.status_code in (429, 503) and model_name != models_to_try[-1]:
                            logger.warning(
                                f"Gemini {model_name} stream error {response.status_code}. Retrying with {models_to_try[-1]}..."
                            )
                            continue
                        response.raise_for_status()

                        async for line in response.aiter_lines():
                            if line.startswith("data:"):
                                raw_data = line[5:].strip()
                                if not raw_data:
                                    continue
                                try:
                                    parsed = json.loads(raw_data)
                                    text_chunk = (
                                        parsed.get("candidates", [{}])[0]
                                        .get("content", {})
                                        .get("parts", [{}])[0]
                                        .get("text", "")
                                    )
                                    if text_chunk:
                                        yield text_chunk
                                except Exception:
                                    continue
                        return
                except (httpx.HTTPStatusError, httpx.TimeoutException, httpx.RequestError) as e:
                    if model_name != models_to_try[-1]:
                        logger.warning(
                            f"Gemini ({model_name}) stream error {e}. Falling back to {models_to_try[-1]}..."
                        )
                        continue
                    raise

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