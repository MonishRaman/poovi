from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.session import get_db
from app.security.dependencies import get_current_user

from app.services.knowledge.document_service import DocumentService
from app.services.knowledge.knowledge_service import KnowledgeService

router = APIRouter(
    prefix="/knowledge",
    tags=["Knowledge"],
)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    file_info = await DocumentService.save(file)

    service = KnowledgeService()

    document = await service.upload_document(
        db,
        user,
        file_info,
    )

    return document