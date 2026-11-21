from abc import ABC, abstractmethod


class BaseTool(ABC):

    @property
    @abstractmethod
    def name(self) -> str:
        """
        Unique name of the tool.
        """
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """
        Description of what the tool does.
        """
        pass

    @property
    def permission_level(self) -> str:
        """
        Permission classification: READ_ONLY, LOW_RISK, or HIGH_RISK.
        """
        return "READ_ONLY"

    @abstractmethod
    async def can_handle(
        self,
        message: str,
        context=None,
    ) -> bool:
        """
        Determine whether this tool can handle
        the given user message.
        """
        pass

    @abstractmethod
    async def execute(
        self,
        db,
        user,
        message: str,
        context=None,
    ):
        """
        Execute the tool.
        """
        pass