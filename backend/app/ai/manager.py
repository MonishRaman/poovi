from app.core.config import settings
from app.ai.providers.openai_provider import OpenAIProvider
from app.ai.providers.gemini_provider import GeminiProvider


class AIManager:

    def __init__(self):

        provider = settings.PREFERRED_AI_PROVIDER.lower()

        if provider == "openai":
            self.provider = OpenAIProvider()

        elif provider == "gemini":
            self.provider = GeminiProvider()

        else:
            raise ValueError(
                "Unsupported AI Provider"
            )

    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ):

        return await self.provider.generate(
            system_prompt,
            user_prompt,
        )