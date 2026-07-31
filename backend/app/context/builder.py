from app.context.models.context_item import ContextItem
from app.context.providers.conversation_provider import ConversationProvider
from app.context.providers.profile_provider import ProfileProvider
from app.context.providers.memory_provider import MemoryProvider
from app.context.providers.planner_provider import PlannerProvider
from app.context.providers.knowledge_provider import KnowledgeProvider
from app.context.providers.brain_provider import BrainProvider


class ContextBuilder:

    def __init__(self):
        self.providers = [
            ConversationProvider(),
            ProfileProvider(),
            MemoryProvider(),
            PlannerProvider(),
            KnowledgeProvider(),
            BrainProvider(),
        ]

    async def build(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ) -> list[ContextItem]:

        contexts = []

        for provider in self.providers:
            res = await provider.get_context(
                db=db,
                user=user,
                conversation_id=conversation_id,
                message=message,
            )
            if isinstance(res, list):
                contexts.extend(res)
            elif res is not None:
                contexts.append(res)

        return contexts