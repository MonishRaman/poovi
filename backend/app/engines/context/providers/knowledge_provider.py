from app.engines.context.context_item import ContextItem
from app.services.knowledge.knowledge_service import KnowledgeService


class KnowledgeProvider:

    def __init__(self):
        self.knowledge_service = KnowledgeService()

    async def get_context(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ):
        if not db or not user or not message:
            return []

        chunks = await KnowledgeService.get_relevant_chunks(
            db=db,
            user=user,
            message=message,
            limit=5,
        )

        if not chunks:
            return []

        context_items = []

        for chunk in chunks:

            context_items.append(
                ContextItem(
                    source="knowledge",
                    data={
                        "document_id": str(chunk.document_id),
                        "chunk_index": chunk.chunk_index,
                        "text": chunk.text,
                    },
                    score=0.0,
                    priority=80,
                    metadata={
                        "type": "document_chunk",
                    },
                )
            )

        return context_items