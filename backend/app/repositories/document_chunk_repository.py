from app.models.document_chunk import DocumentChunk
from app.models.document import Document


class DocumentChunkRepository:

    @staticmethod
    def create(
        db,
        chunk,
    ):

        db.add(chunk)

        db.commit()

        db.refresh(chunk)

        return chunk

    @staticmethod
    def bulk_create(
        db,
        chunks,
    ):

        db.add_all(chunks)

        db.commit()

    @staticmethod
    def semantic_search(
        db,
        user_id,
        embedding,
        limit=5,
    ):
        if not db or not user_id or not embedding:
            return []

        try:
            return (
                db.query(DocumentChunk)
                .join(Document)
                .filter(Document.user_id == user_id)
                .order_by(
                    DocumentChunk.embedding.cosine_distance(
                        embedding
                    )
                )
                .limit(limit)
                .all()
            )
        except Exception:
            return []