from app.tools.base import BaseTool
from app.tools.result import ToolResult


class ConversationTool(BaseTool):

    @property
    def name(self) -> str:
        return "conversation"

    @property
    def description(self) -> str:
        return "Handles general conversation, dialogue, and chit-chat with the user."

    async def can_handle(
        self,
        message: str,
        context=None,
    ) -> bool:
        # Fallback conversation tool handles all general dialog
        return True

    async def execute(
        self,
        db,
        user,
        message: str,
        context=None,
    ) -> ToolResult:
        return ToolResult(
            success=True,
            tool_name=self.name,
            data={"message": message},
            message="Ready for standard conversational reasoning.",
            should_continue=True,
        )
