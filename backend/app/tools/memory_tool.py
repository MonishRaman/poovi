from app.tools.base import BaseTool
from app.tools.result import ToolResult
from app.repositories.memory_repository import MemoryRepository


class MemoryTool(BaseTool):

    @property
    def name(self) -> str:
        return "memory"

    @property
    def description(self) -> str:
        return (
            "Searches and retrieves information stored "
            "in the user's long-term memory."
        )

    async def can_handle(
        self,
        message: str,
        context=None,
    ) -> bool:

        message_lower = message.lower()

        memory_keywords = [
            "what do you remember",
            "what do you know about me",
            "do you remember",
            "remember about",
            "my memories",
            "my memory",
            "what did i tell you",
            "what have i told you",
            "do you recall",
            "recall",
        ]

        return any(
            keyword in message_lower
            for keyword in memory_keywords
        )

    async def execute(
        self,
        db,
        user,
        message: str,
        context=None,
    ) -> ToolResult:

        if user is None:

            return ToolResult(
                success=False,
                tool_name=self.name,
                message="User information is unavailable.",
            )

        if db is None:

            return ToolResult(
                success=False,
                tool_name=self.name,
                message="Database session is unavailable.",
            )

        memories = MemoryRepository.get_recent(
            db=db,
            user_id=user.id,
            limit=10,
        )

        data = []

        for memory in memories:

            data.append(
                {
                    "id": str(memory.id),
                    "title": memory.title,
                    "content": memory.content,
                    "category": memory.category,
                    "importance_score": memory.importance_score,
                    "importance_level": memory.importance_level,
                    "memory_type": memory.memory_type,
                    "tags": memory.tags or [],
                    "is_pinned": memory.is_pinned,
                }
            )

        return ToolResult(
            success=True,
            tool_name=self.name,
            data=data,
            message=(
                f"Retrieved {len(data)} "
                "memories successfully."
            ),
            should_continue=True,
        )