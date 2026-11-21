from app.engines.knowledge.embedding import EmbeddingEngine
from app.repositories.document_chunk_repository import DocumentChunkRepository
from app.core.config import settings
from app.core.logger import logger


class SemanticSearchEngine:

    def __init__(self):
        self.embedding = EmbeddingEngine()

    async def search(
        self,
        db,
        user,
        query: str,
        limit: int = 5,
        threshold: float | None = None,
    ):
        """
        Search the vector database and return the most relevant chunks with similarity scores.
        """
        if not db or not user or not getattr(user, "id", None):
            return []

        eff_threshold = threshold if threshold is not None else settings.KNOWLEDGE_SIMILARITY_THRESHOLD

        logger.info(
            f"Generating query embedding for search query: '{query[:60]}...' (threshold: {eff_threshold}, limit: {limit})"
        )

        query_embedding = await self.embedding.generate_embedding(
            query
        )

        return DocumentChunkRepository.semantic_search(
            db=db,
            user_id=user.id,
            embedding=query_embedding,
            limit=limit,
            threshold=eff_threshold,
        )