from sqlalchemy import func
from app.models.document import Document
from app.models.document_chunk import DocumentChunk


class DocumentRepository:

    @staticmethod
    def create(
        db,
        document,
    ):

        db.add(document)

        db.commit()

        db.refresh(document)

        return document

    @staticmethod
    def count_documents(db, user_id):
        return (
            db.query(func.count(Document.id))
            .filter(Document.user_id == user_id)
            .scalar()
            or 0
        )

    @staticmethod
    def count_chunks(db, user_id):
        return (
            db.query(func.count(DocumentChunk.id))
            .join(Document, DocumentChunk.document_id == Document.id)
            .filter(Document.user_id == user_id)
            .scalar()
            or 0
        )

    @staticmethod
    def storage_used(db, user_id):
        return (
            db.query(func.sum(Document.size))
            .filter(Document.user_id == user_id)
            .scalar()
            or 0
        )