from uuid import UUID
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    conversation_id: UUID | None = None
    message: str


class SourceCitation(BaseModel):
    document_id: str | None = None
    filename: str
    chunk_index: int | None = None
    similarity: float | None = None


class ChatResponse(BaseModel):
    response: str
    conversation_id: UUID | None = None
    sources: list[SourceCitation] = Field(default_factory=list)
    actions: list[str] = Field(default_factory=list)