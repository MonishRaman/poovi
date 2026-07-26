from app.ai.providers.base import BaseAIProvider
from app.core.config import settings


class AnthropicProvider(BaseAIProvider):

    @property
    def model_name(self) -> str:
        return settings.ANTHROPIC_MODEL

    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        raise NotImplementedError("AnthropicProvider is not implemented yet")

    async def generate_embedding(
        self,
        text: str,
    ) -> list[float]:
        raise NotImplementedError("AnthropicProvider.generate_embedding is not implemented yet")
