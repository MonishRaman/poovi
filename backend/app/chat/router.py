from fastapi import APIRouter

from app.chat.schemas import (
    ChatRequest,
    ChatResponse,
)
from app.chat.service import ChatService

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
):

    response = await ChatService.chat(
        request.message
    )

    return ChatResponse(
        response=response
    )