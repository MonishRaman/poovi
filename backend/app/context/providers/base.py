from abc import ABC, abstractmethod


class BaseContextProvider(ABC):

    @abstractmethod
    async def get_context(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ):
        pass