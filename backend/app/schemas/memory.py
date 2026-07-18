from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class MemoryBase(BaseModel):
    title: str
    content: str
    category: str
    importance: int = 3
    memory_type: str
    source: str = "user"
    tags: list[str] = []
    is_pinned: bool = False
    expires_at: datetime | None = None


class MemoryCreate(MemoryBase):
    pass


class MemoryUpdate(BaseModel):
    title: str | None = None
    content: str | None = None
    category: str | None = None
    importance: int | None = None
    memory_type: str | None = None
    source: str | None = None
    tags: list[str] | None = None
    is_pinned: bool | None = None
    expires_at: datetime | None = None


class MemoryResponse(MemoryBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)