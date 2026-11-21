from uuid import UUID
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, status, BackgroundTasks
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.security.dependencies import get_current_user
from app.core.enums import DocumentStatus
from app.models.document import Document
from app.repositories.document_repository import DocumentRepository
from app.services.knowledge.document_service import DocumentService
from app.services.knowledge.knowledge_service import KnowledgeService

router = APIRouter(
    prefix="/knowledge",
    tags=["Knowledge"],
)


class KnowledgeSearchRequest(BaseModel):
    query: str
    limit: int = 5


@router.post("/upload", status_code=status.HTTP_202_ACCEPTED)
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    run_sync: bool = False,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    try:
        file_info = await DocumentService.save(file, db=db, user_id=user.id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )

    service = KnowledgeService()

    # Duplicate check: If identical ready file exists, return it
    existing = (
        db.query(Document)
        .filter(
            Document.user_id == user.id,
            Document.filename == file_info["filename"],
            Document.size == file_info["size"],
            Document.status == DocumentStatus.READY,
        )
        .first()
    )
    if existing:
        return existing

    doc = Document(
        user_id=user.id,
        filename=file_info["filename"],
        title=file_info["filename"],
        file_type=file_info["file_type"],
        size=file_info["size"],
        status=DocumentStatus.PROCESSING,
    )
    document = DocumentRepository.create(db, doc)

    if run_sync:
        await service.process_document(db, document, file_info["filepath"])
    else:
        background_tasks.add_task(
            service.process_document_background,
            document_id=document.id,
            filepath=file_info["filepath"],
        )

    return document


@router.get("/documents")
def list_documents(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    docs = DocumentRepository.get_all(db, user.id)
    doc_count = DocumentRepository.count_documents(db, user.id)
    chunk_count = DocumentRepository.count_chunks(db, user.id)
    storage_used = DocumentRepository.storage_used(db, user.id)

    return {
        "documents": [
            {
                "id": str(d.id),
                "filename": d.filename,
                "title": d.title,
                "file_type": d.file_type,
                "size": d.size,
                "status": d.status,
                "created_at": d.created_at,
            }
            for d in docs
        ],
        "stats": {
            "total_documents": doc_count,
            "total_chunks": chunk_count,
            "storage_used_bytes": storage_used,
        },
    }


@router.get("/documents/{document_id}")
def get_document(
    document_id: UUID,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    doc = DocumentRepository.get_by_id(db, user.id, document_id)
    if not doc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )
    return doc


@router.delete("/documents/{document_id}")
def delete_document(
    document_id: UUID,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    success = DocumentRepository.delete(db, user.id, document_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found or access denied",
        )
    return {"message": "Document deleted successfully"}


@router.post("/search")
async def search_knowledge(
    req: KnowledgeSearchRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    chunks = await KnowledgeService.get_relevant_chunks(
        db=db,
        user=user,
        message=req.query,
        limit=req.limit,
    )
    return {"query": req.query, "results": chunks}
