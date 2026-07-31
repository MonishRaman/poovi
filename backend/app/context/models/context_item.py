from dataclasses import dataclass, field
from typing import Any


@dataclass
class ContextItem:

    source: str

    data: Any

    score: float = 0.0

    priority: int = 0

    metadata: dict = field(default_factory=dict)