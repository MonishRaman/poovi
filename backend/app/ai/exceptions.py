class AIProviderError(Exception):
    pass


class ProviderUnavailableError(AIProviderError):
    pass


class InvalidAIResponseError(AIProviderError):
    pass
