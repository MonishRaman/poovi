from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.chat.schemas import (
    ChatRequest,
    ChatResponse,
)
from app.engines.conversation.engine import ConversationEngine
from app.database.session import get_db
from app.security.dependencies import get_current_user

router = APIRouter(
    prefix="/api/v1/chat",
    tags=["Chat"],
)


@router.post(
    "",
    response_model=ChatResponse,
)
async def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    engine = ConversationEngine()

    response = await engine.process(
        user=current_user,
        db=db,
        message=request.message,
    )

    return ChatResponse(
        response=response
    )