from app.tools.base import BaseTool
from app.tools.registry import ToolRegistry
from app.tools.result import ToolResult


class TestTool(BaseTool):

    @property
    def name(self) -> str:
        return "test"

    @property
    def description(self) -> str:
        return "A test tool."

    async def can_handle(
        self,
        message: str,
        context=None,
    ) -> bool:
        return True

    async def execute(
        self,
        db,
        user,
        message: str,
        context=None,
    ):
        return ToolResult(
            success=True,
            tool_name=self.name,
            data="Test successful",
        )


registry = ToolRegistry()

tool = TestTool()

registry.register(tool)

print("Registered tools:")
print(
    [
        tool.name
        for tool in registry.get_all()
    ]
)

print(
    "Has test tool:",
    registry.has("test")
)

print(
    "Get test tool:",
    registry.get("test")
)