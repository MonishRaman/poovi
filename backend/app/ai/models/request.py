from pydantic import BaseModel


class AIRequest(BaseModel):

    system_prompt: str

    user_prompt: str

    temperature: float = 0.2

    max_tokens: int = 2048

    response_format: str = "text"

    provider: str | None = None
