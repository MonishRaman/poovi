from app.context.models.context_item import ContextItem
from app.context.providers.base import BaseContextProvider
from app.services.knowledge.knowledge_service import KnowledgeService
from app.core.config import settings
from app.core.logger import logger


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

        try:
            chunks = await KnowledgeService.get_relevant_chunks(
                db=db,
                user=user,
                message=message,
                limit=settings.KNOWLEDGE_MAX_CHUNKS,
                threshold=settings.KNOWLEDGE_SIMILARITY_THRESHOLD,
            )

            context_items = []
            for chunk in chunks:
                if isinstance(chunk, dict):
                    similarity = float(chunk.get("similarity", 1.0))
                    doc_id = str(chunk.get("document_id", ""))
                    filename = chunk.get("filename", "Document")
                    chunk_idx = chunk.get("chunk_index")
                else:
                    similarity = float(getattr(chunk, "similarity", 1.0))
                    doc_id = str(getattr(chunk, "document_id", ""))
                    filename = getattr(chunk, "filename", "Document")
                    chunk_idx = getattr(chunk, "chunk_index", None)

                context_items.append(
                    ContextItem(
                        source="knowledge",
                        data=chunk,
                        score=similarity,
                        priority=70,
                        metadata={
                            "document_id": doc_id,
                            "filename": filename,
                            "chunk_index": chunk_idx,
                            "similarity": similarity,
                        },
                    )
                )

            return context_items
        except Exception as e:
            logger.exception("KnowledgeProvider failed to retrieve context: %s", e)
            return []