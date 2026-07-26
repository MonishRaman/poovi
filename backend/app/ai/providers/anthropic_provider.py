from app.ai.providers.base import BaseAIProvider


class AnthropicProvider(BaseAIProvider):

    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        raise NotImplementedError("AnthropicProvider is not implemented yet")
