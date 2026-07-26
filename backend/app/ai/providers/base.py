from abc import ABC, abstractmethod


class BaseAIProvider(ABC):

    @property
    @abstractmethod
    def model_name(self) -> str:
        pass

    @abstractmethod
    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        pass

    @abstractmethod
    async def generate_embedding(
        self,
        text: str,
    ) -> list[float]:
        pass