from typing import Literal

from pydantic import BaseModel


class MemoryExtraction(BaseModel):

    remember: bool

    category: str | None = None

    title: str | None = None

    content: str | None = None

    importance_level: Literal[
        "low",
        "medium",
        "high",
    ] | None = None

    importance_score: int | None = None