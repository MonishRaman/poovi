from app.context.models.context_item import ContextItem
from app.context.providers.base import BaseContextProvider
from app.services.knowledge.knowledge_service import KnowledgeService


class KnowledgeProvider(BaseContextProvider):

    async def get_context(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ):
        if not user or not db:
            return []

        chunks = await KnowledgeService.get_relevant_chunks(
            db=db,
            user=user,
            message=message,
            limit=5,
        )

        return [
            ContextItem(
                source="knowledge",
                data=chunk,
                score=1.0,
                priority=70,
            )
            for chunk in chunks
        ]