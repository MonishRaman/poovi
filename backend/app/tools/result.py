from dataclasses import dataclass
from typing import Any


@dataclass
class ToolResult:

    success: bool

    tool_name: str

    data: Any = None

    message: str | None = None

    should_continue: bool = False