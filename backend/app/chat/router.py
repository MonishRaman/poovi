from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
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

    result = await engine.process(
        db=db,
        user=current_user,
        conversation_id=request.conversation_id,
        message=request.message,
    )

    return ChatResponse(
        response=result["response"],
        conversation_id=result["conversation_id"],
        sources=result.get("sources", []),
        actions=result.get("actions", []),
    )


@router.post("/stream")
async def chat_stream(
    request: ChatRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    engine = ConversationEngine()

    return StreamingResponse(
        engine.process_stream(
            db=db,
            user=current_user,
            conversation_id=request.conversation_id,
            message=request.message,
        ),
        media_type="text/event-stream",
    )