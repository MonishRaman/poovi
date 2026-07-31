from uuid import UUID
from datetime import datetime
from pydantic import BaseModel


class ConversationMessageSchema(BaseModel):
    id: UUID
    role: str
    content: str
    created_at: datetime | None = None

    class Config:
        from_attributes = True


class ConversationCreateRequest(BaseModel):
    title: str | None = "New Chat"


class ConversationUpdateRequest(BaseModel):
    title: str


class ConversationResponse(BaseModel):
    conversation_id: UUID
    title: str | None
    created_at: datetime | None = None

    class Config:
        from_attributes = True


class ConversationDetailResponse(BaseModel):
    conversation_id: UUID
    title: str | None
    messages: list[ConversationMessageSchema] = []

    class Config:
        from_attributes = True
