from app.ai.providers.gemini_provider import GeminiProvider


class ProviderFactory:

    @staticmethod
    def create():

        return GeminiProvider()