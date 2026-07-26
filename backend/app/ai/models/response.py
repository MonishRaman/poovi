from datetime import datetime
from pydantic import BaseModel, Field


class AIResponse(BaseModel):

    content: str

    provider: str

    model: str

    created_at: datetime = Field(default_factory=datetime.utcnow)

    prompt_tokens: int | None = None

    completion_tokens: int | None = None

    total_tokens: int | None = None
