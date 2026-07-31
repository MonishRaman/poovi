from app.context.models.context_item import ContextItem
from app.context.providers.base import BaseContextProvider
from app.repositories.conversation_repository import ConversationRepository


class ConversationProvider(BaseContextProvider):

    async def get_context(
        self,
        db,
        user,
        message: str,
    ):
        active_conversation_id = getattr(user, "active_conversation_id", None) if user else None

        if not active_conversation_id:
            return []

        messages = ConversationRepository.get_recent_messages(
            db=db,
            conversation_id=active_conversation_id,
            limit=10,
        )

        context = []

        for msg in messages:
            context.append(
                ContextItem(
                    source="conversation",
                    data={
                        "role": getattr(msg, "role", "user"),
                        "content": getattr(msg, "content", ""),
                        "timestamp": getattr(msg, "created_at", None),
                    },
                    score=1.0,
                    priority=90,
                )
            )

        return context