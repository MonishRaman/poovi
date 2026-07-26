from app.ai.providers.gemini_provider import GeminiProvider
from app.ai.providers.openai_provider import OpenAIProvider
from app.ai.providers.anthropic_provider import AnthropicProvider


class AIProviderFactory:

    @staticmethod
    def create(provider: str):

        provider = provider.lower()

        if provider == "gemini":
            return GeminiProvider()

        if provider == "openai":
            return OpenAIProvider()

        if provider == "anthropic":
            return AnthropicProvider()

        raise ValueError(f"Unknown provider: {provider}")
