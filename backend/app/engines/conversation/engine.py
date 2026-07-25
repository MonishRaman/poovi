from app.context.service import ContextService
from app.chat.service import ChatService
from app.container.dependencies import get_memory_service
from app.memory.extractor import MemoryExtractor
from app.engines.goals.goal_engine import GoalEngine


class ConversationEngine:

    def __init__(self):

        self.chat_service = ChatService()
        self.memory_extractor = MemoryExtractor()
        self.memory_service = get_memory_service()
        self.goal_engine = GoalEngine()

    async def process(
        self,
        user,
        db,
        message: str,
    ):

        # Step 1
        context = ContextService.build_context(
            db=db,
            user_id=user.id,
            user_message=message,
        )

        # Step 2
        response = await self.chat_service.generate(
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

        await self.goal_engine.process(
            user.id,
            message,
        )

        return response