from app.context.models.context_item import ContextItem
from app.context.providers.base import BaseContextProvider
from app.repositories.conversation_repository import ConversationRepository
from app.services.conversation.conversation_service import ConversationService


class ConversationProvider(BaseContextProvider):

    async def get_context(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ):
        if not conversation_id or not db or not user:
            return []

        # Validate conversation ownership
        if not ConversationService.validate_user_access(
            db=db,
            conversation_id=conversation_id,
            user_id=user.id,
        ):
            return []

        messages = ConversationRepository.get_recent_messages(
            db=db,
            conversation_id=conversation_id,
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