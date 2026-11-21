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
    def get_all(db, user_id):
        return (
            db.query(Document)
            .filter(Document.user_id == user_id)
            .order_by(Document.created_at.desc())
            .all()
        )

    @staticmethod
    def get_by_id(db, user_id, doc_id):
        return (
            db.query(Document)
            .filter(Document.id == doc_id, Document.user_id == user_id)
            .first()
        )

    @staticmethod
    def delete(db, user_id, doc_id):
        doc = db.query(Document).filter(Document.id == doc_id, Document.user_id == user_id).first()
        if doc:
            db.query(DocumentChunk).filter(DocumentChunk.document_id == doc_id).delete()
            db.delete(doc)
            db.commit()
            return True
        return False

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