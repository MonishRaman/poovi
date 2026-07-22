from app.core.config import settings
from app.ai.providers.openai_provider import OpenAIProvider
from app.ai.providers.gemini_provider import GeminiProvider
from app.ai.provider_factory import ProviderFactory

class AIManager:

    def __init__(self):

        self.provider = ProviderFactory.create()

        provider = settings.PREFERRED_AI_PROVIDER.lower()

        if provider == "openai":
            self.provider = OpenAIProvider()

        elif provider == "gemini":
            self.provider = GeminiProvider()

        else:
            raise ValueError(
                "Unsupported AI Provider"
            )

    async def generate_text(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:

        return await self.provider.generate(
            system_prompt,
            user_prompt,
        )

    async def generate_json(
        self,
        system_prompt: str,
        user_prompt: str,
    ):

        return await self.provider.generate_json(
            system_prompt,
            user_prompt,
        )