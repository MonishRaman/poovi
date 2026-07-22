from app.chat.service import ChatService
from app.container.dependencies import (
    get_context_service,
    get_memory_service,
)
from app.memory.extractor import MemoryExtractor


class ConversationEngine:

    def __init__(self):

        self.context_service = get_context_service()
        self.chat_service = ChatService()
        self.memory_extractor = MemoryExtractor()
        self.memory_service = get_memory_service()

    async def process(
        self,
        user,
        message: str,
    ):

        # Step 1
        context = await self.context_service.build_context(
            user.id
        )

        # Step 2
        response = await self.chat_service.generate(
            user=user,
            message=message,
            context=context,
        )

        # Step 3
        memory = await self.memory_extractor.extract(
            message=message,
            response=response,
        )

        # Step 4
        if memory and memory.remember:

            self.memory_service.create_memory(

                user_id=user.id,

                category=memory.category,

                title=memory.title,

                content=memory.content,

                importance_level=memory.importance_level,

                importance_score=memory.importance_score,

            )

        return response