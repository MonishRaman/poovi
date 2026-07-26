from app.ai.providers.base import BaseAIProvider


class OpenAIProvider(BaseAIProvider):

    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        raise NotImplementedError("OpenAIProvider is not implemented yet")