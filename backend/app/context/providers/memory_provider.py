from app.context.models.context_item import ContextItem
from app.context.providers.base import BaseContextProvider
from app.services.memory.memory_service import MemoryService


class MemoryProvider(BaseContextProvider):

    async def get_context(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ):
        if not user or not db:
            return []

        memories = await MemoryService.get_relevant_memories(
            db=db,
            user=user,
            message=message,
            limit=10,
        )

        return [
            ContextItem(
                source="memory",
                data=memory,
                score=float(getattr(memory, "importance_score", 3) or 3),
                priority=80,
            )
            for memory in memories
        ]