import asyncio

from app.tools.base import BaseTool
from app.tools.registry import ToolRegistry
from app.tools.result import ToolResult
from app.tools.orchestrator import ToolOrchestrator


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

        return "test" in message.lower()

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
            data="Tool executed successfully.",
        )


async def main():

    registry = ToolRegistry()

    registry.register(
        TestTool()
    )

    orchestrator = ToolOrchestrator(
        registry=registry
    )

    result = await orchestrator.execute(
        db=None,
        user=None,
        message="Run a test",
    )

    print("=" * 60)
    print("TOOL ORCHESTRATOR TEST")
    print("=" * 60)

    print("Success:", result.success)
    print("Tool:", result.tool_name)
    print("Data:", result.data)
    print("Message:", result.message)
    print("Continue:", result.should_continue)

    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())