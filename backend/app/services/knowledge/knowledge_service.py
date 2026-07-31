from app.core.logger import logger
from app.core.enums import DocumentStatus
from app.engines.knowledge.engine import KnowledgeEngine
from app.models.document import Document
from app.models.document_chunk import DocumentChunk
from app.repositories.document_repository import DocumentRepository
from app.repositories.document_chunk_repository import (
    DocumentChunkRepository,
)


class KnowledgeService:

    engine = KnowledgeEngine()

    def __init__(self):
        self.engine = KnowledgeEngine()

    @classmethod
    async def get_relevant_chunks(
        cls,
        db,
        user,
        message: str,
        limit: int = 5,
    ):
        if not user or not db:
            return []

        return await cls.engine.search.search(
            db=db,
            user=user,
            query=message,
            limit=limit,
        )

    async def upload_document(
        self,
        db,
        user,
        file_info: dict,
    ):

        doc = Document(
            user_id=user.id,
            filename=file_info.get("filename", ""),
            title=file_info.get("filename", "Untitled"),
            file_type=file_info.get("file_type", file_info.get("extension", "")),
            size=file_info.get("size", 0),
            status=DocumentStatus.PROCESSING,
        )

        document = DocumentRepository.create(db, doc)

        try:
            await self.process_document(
                db=db,
                document=document,
                filepath=file_info["filepath"],
            )
        except Exception:
            document.status = DocumentStatus.FAILED
            db.commit()
            raise

        return document

    async def process_document(
        self,
        db,
        document,
        filepath,
    ):

        logger.info(
            f"Started processing document: {document.filename}"
        )

        try:

            # ----------------------------------------
            # Step 1 : Extract + Chunk + Embed
            # ----------------------------------------
            engine_result = await self.engine.process_document(
                filepath
            )

            chunks = engine_result["chunks"]

            logger.info(
                f"Generated {len(chunks)} chunks."
            )

            # ----------------------------------------
            # Step 2 : Create Chunk Objects
            # ----------------------------------------
            db_chunks = []

            for chunk in chunks:

                db_chunks.append(
                    DocumentChunk(
                        document_id=document.id,
                        chunk_index=chunk["index"],
                        text=chunk["text"],
                        embedding=chunk["embedding"],
                    )
                )

            # ----------------------------------------
            # Step 3 : Bulk Insert
            # ----------------------------------------
            DocumentChunkRepository.bulk_create(
                db,
                db_chunks,
            )

            logger.info(
                "Chunks saved successfully."
            )

            # ----------------------------------------
            # Step 4 : Update Document Status
            # ----------------------------------------
            document.status = DocumentStatus.READY

            db.commit()
            db.refresh(document)

            logger.info(
                f"Document {document.id} processed successfully."
            )

            # ----------------------------------------
            # Step 5 : Return Metadata
            # ----------------------------------------
            return {
                "document_id": str(document.id),
                "filename": document.filename,
                "status": document.status,
                "characters": engine_result["document"]["characters"],
                "words": engine_result["document"]["words"],
                "chunks": engine_result["document"]["chunks"],
                "preview": (
                    engine_result["text"][:500]
                    if engine_result.get("text")
                    else ""
                ),
            }

        except Exception as e:

            logger.exception(
                f"Knowledge processing failed: {e}"
            )

            db.rollback()

            document.status = DocumentStatus.FAILED

            db.commit()

            raise