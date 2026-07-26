from app.ai.embeddings.gemini_embedding import GeminiEmbeddingProvider


class EmbeddingProviderFactory:

    @staticmethod
    def create(provider: str):

        provider = provider.lower()

        if provider == "gemini":
            return GeminiEmbeddingProvider()

        if provider == "openai":
            return OpenAIEmbeddingProvider()

        if provider == "anthropic":
            return AnthropicEmbeddingProvider()

        raise ValueError(
            f"Embedding provider '{provider}' not supported."
        )