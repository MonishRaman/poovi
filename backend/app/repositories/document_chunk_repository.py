from app.models.document_chunk import DocumentChunk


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