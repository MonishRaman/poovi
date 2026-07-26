import asyncio

from app.ai.factory import AIProviderFactory
from app.ai.models.request import AIRequest
from app.ai.models.response import AIResponse
from app.ai.exceptions import AIProviderError

from app.core.config import settings


class AIOrchestrator:

    async def generate(
        self,
        request: AIRequest,
    ) -> AIResponse:

        provider_name = (
            request.provider
            or settings.PREFERRED_AI_PROVIDER
        )

        provider = AIProviderFactory.create(
            provider_name
        )

        retry_count = getattr(settings, "AI_RETRY_COUNT", 3)

        response = None

        for attempt in range(retry_count):

            try:

                response = await provider.generate(
                    system_prompt=request.system_prompt,
                    user_prompt=request.user_prompt,
                )

                break

            except Exception as e:

                if attempt == retry_count - 1:
                    raise AIProviderError(str(e))

                await asyncio.sleep(1)

        return AIResponse(
            content=response,
            provider=provider_name,
            model=settings.GEMINI_MODEL,
        )
