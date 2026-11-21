from app.models.document_chunk import DocumentChunk
from app.models.document import Document
from app.exceptions.knowledge import KnowledgeSearchError
from app.core.logger import logger


class DocumentChunkRepository:

    @staticmethod
    def create(
        db,
        chunk,
    ):
        try:
            db.add(chunk)
            db.commit()
            db.refresh(chunk)
            return chunk
        except Exception as e:
            db.rollback()
            logger.exception("CREATE CHUNK ERROR: %s", e)
            raise

    @staticmethod
    def bulk_create(
        db,
        chunks,
    ):
        try:
            db.add_all(chunks)
            db.commit()
        except Exception as e:
            db.rollback()
            logger.exception("BULK CREATE CHUNKS ERROR: %s", e)
            raise

    @staticmethod
    def semantic_search(
        db,
        user_id,
        embedding,
        limit: int = 5,
        threshold: float | None = None,
    ):
        """
        Perform vector cosine distance search against user-owned document chunks.
        Returns structured results with document filename, chunk metadata, and similarity score.
        """
        if not db or not user_id or not embedding:
            return []

        try:
            distance_col = DocumentChunk.embedding.cosine_distance(embedding).label("distance")

            query = (
                db.query(DocumentChunk, Document.filename, distance_col)
                .join(Document, Document.id == DocumentChunk.document_id)
                .filter(Document.user_id == user_id)
                .order_by(distance_col)
                .limit(limit)
            )

            raw_results = query.all()

            results = []
            for chunk, filename, distance in raw_results:
                # Cosine similarity = 1 - cosine_distance
                dist_val = float(distance) if distance is not None else 1.0
                similarity = round(max(0.0, min(1.0, 1.0 - dist_val)), 4)

                if threshold is not None and similarity < threshold:
                    continue

                results.append(
                    {
                        "id": str(chunk.id),
                        "document_id": str(chunk.document_id),
                        "filename": filename,
                        "chunk_index": chunk.chunk_index,
                        "text": chunk.text,
                        "similarity": similarity,
                        "chunk": chunk,
                    }
                )

            return results
        except Exception as e:
            db.rollback()
            logger.exception("SEMANTIC SEARCH ERROR: %s", e)
            raise KnowledgeSearchError(f"Semantic search failed: {e}") from e