from fastapi import APIRouter, Depends

from app.chat.schemas import (
    ChatRequest,
    ChatResponse,
)
from app.engines.conversation.engine import ConversationEngine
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
    current_user=Depends(get_current_user),
):

    engine = ConversationEngine()

    response = await engine.process(
        user=current_user,
        message=request.message,
    )

    return ChatResponse(
        response=response
    )