import asyncio

from app.ai.embeddings.factory import EmbeddingProviderFactory
from app.ai.exceptions import AIProviderError
from app.ai.factory import AIProviderFactory
from app.ai.models.request import AIRequest
from app.ai.models.response import AIResponse
from app.core.config import settings


class AIOrchestrator:

    def _get_provider(self, provider: str | None):
        provider_name = provider or settings.PREFERRED_AI_PROVIDER
        return provider_name, AIProviderFactory.create(provider_name)

    async def generate(
        self,
        request: AIRequest,
    ) -> AIResponse:

        provider_name, provider = self._get_provider(request.provider)
        response = None

        for attempt in range(settings.AI_RETRY_COUNT):
            try:
                response = await provider.generate(
                    system_prompt=request.system_prompt,
                    user_prompt=request.user_prompt,
                )
                break
            except Exception as e:
                if attempt == settings.AI_RETRY_COUNT - 1:
                    raise AIProviderError(str(e))
                delay = 2 ** attempt
                await asyncio.sleep(delay)

        return AIResponse(
            content=response,
            provider=provider_name,
            model=provider.model_name,
        )

    async def generate_stream(
        self,
        request: AIRequest,
    ):
        provider_name, provider = self._get_provider(request.provider)
        if hasattr(provider, "generate_stream"):
            async for chunk in provider.generate_stream(
                system_prompt=request.system_prompt,
                user_prompt=request.user_prompt,
            ):
                yield chunk
        else:
            response = await self.generate(request)
            yield response.content

    async def generate_embedding(
        self,
        text: str,
        provider: str | None = None,
    ) -> list[float]:

        provider_name = provider or settings.PREFERRED_AI_PROVIDER
        embedding_provider = EmbeddingProviderFactory.create(provider_name)
        embedding = None

        for attempt in range(settings.AI_RETRY_COUNT):
            try:
                embedding = await embedding_provider.embed(text)
                break
            except Exception as e:
                if attempt == settings.AI_RETRY_COUNT - 1:
                    raise AIProviderError(str(e))
                await asyncio.sleep(1)

        return embedding