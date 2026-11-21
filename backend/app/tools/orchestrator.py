from app.tools.registry import ToolRegistry
from app.tools.result import ToolResult


class ToolOrchestrator:

    def __init__(
        self,
        registry: ToolRegistry | None = None,
    ):
        self.registry = registry or ToolRegistry()

    async def find_tool(
        self,
        message: str,
        context=None,
    ):
        """
        Find the first tool capable of handling
        the given user message.
        """

        tools = self.registry.get_all()

        for tool in tools:

            try:

                can_handle = await tool.can_handle(
                    message=message,
                    context=context,
                )

                if can_handle:
                    return tool

            except Exception:
                continue

        return None

    async def execute(
        self,
        db,
        user,
        message: str,
        context=None,
    ) -> ToolResult:

        tool = await self.find_tool(
            message=message,
            context=context,
        )

        if tool is None:

            return ToolResult(
                success=False,
                tool_name="orchestrator",
                message="No suitable tool found.",
                should_continue=True,
            )

        try:

            result = await tool.execute(
                db=db,
                user=user,
                message=message,
                context=context,
            )

            if isinstance(result, ToolResult):
                return result

            return ToolResult(
                success=True,
                tool_name=tool.name,
                data=result,
            )

        except Exception as exc:

            return ToolResult(
                success=False,
                tool_name=tool.name,
                message=str(exc),
                should_continue=False,
            )