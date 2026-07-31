from app.engines.knowledge.embedding import EmbeddingEngine
from app.repositories.document_chunk_repository import DocumentChunkRepository


class SemanticSearchEngine:

    def __init__(self):
        self.embedding = EmbeddingEngine()

    async def search(
        self,
        db,
        user,
        query: str,
        limit: int = 5,
    ):
        """
        Search the vector database
        and return the most relevant chunks.
        """
        if not db or not user or not user.id:
            return []

        query_embedding = await self.embedding.generate_embedding(
            query
        )

        return DocumentChunkRepository.semantic_search(
            db=db,
            user_id=user.id,
            embedding=query_embedding,
            limit=limit,
        )