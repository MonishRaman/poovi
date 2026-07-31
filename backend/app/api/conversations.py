from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.security.dependencies import get_current_user
from app.services.conversation.conversation_service import ConversationService
from app.schemas.conversation import (
    ConversationCreateRequest,
    ConversationUpdateRequest,
    ConversationResponse,
    ConversationDetailResponse,
)

router = APIRouter(
    prefix="/api/v1/conversations",
    tags=["Conversations"],
)


@router.post(
    "",
    response_model=ConversationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_conversation(
    request: ConversationCreateRequest = ConversationCreateRequest(),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    conv = ConversationService.create_conversation(
        db=db,
        user=current_user,
        title=request.title,
    )
    return ConversationResponse(
        conversation_id=conv.id,
        title=conv.title,
        created_at=conv.created_at,
    )


@router.get(
    "",
    response_model=list[ConversationResponse],
)
def get_conversations(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    convs = ConversationService.get_user_conversations(
        db=db,
        user_id=current_user.id,
    )
    return [
        ConversationResponse(
            conversation_id=c.id,
            title=c.title,
            created_at=c.created_at,
        )
        for c in convs
    ]


@router.get(
    "/{conversation_id}",
    response_model=ConversationDetailResponse,
)
def get_conversation(
    conversation_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    conv = ConversationService.get_by_id(
        db=db,
        conversation_id=conversation_id,
        user_id=current_user.id,
    )
    if not conv:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found",
        )
    return ConversationDetailResponse(
        conversation_id=conv.id,
        title=conv.title,
        messages=conv.messages,
    )


@router.patch(
    "/{conversation_id}",
    response_model=ConversationResponse,
)
def rename_conversation(
    conversation_id: UUID,
    request: ConversationUpdateRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    conv = ConversationService.rename_conversation(
        db=db,
        conversation_id=conversation_id,
        user_id=current_user.id,
        title=request.title,
    )
    if not conv:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found",
        )
    return ConversationResponse(
        conversation_id=conv.id,
        title=conv.title,
        created_at=conv.created_at,
    )


@router.delete(
    "/{conversation_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_conversation(
    conversation_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    deleted = ConversationService.delete_conversation(
        db=db,
        conversation_id=conversation_id,
        user_id=current_user.id,
    )
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found",
        )
    return None
