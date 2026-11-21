from app.tools.base import BaseTool


class ToolRegistry:

    def __init__(self):
        self._tools: dict[str, BaseTool] = {}

    def register(
        self,
        tool: BaseTool,
    ) -> None:
        """
        Register a tool in the registry.
        """

        if not isinstance(tool, BaseTool):
            raise TypeError(
                "Only BaseTool instances can be registered."
            )

        if tool.name in self._tools:
            raise ValueError(
                f"Tool '{tool.name}' is already registered."
            )

        self._tools[tool.name] = tool

    def unregister(
        self,
        tool_name: str,
    ) -> None:
        """
        Remove a tool from the registry.
        """

        self._tools.pop(
            tool_name,
            None,
        )

    def get(
        self,
        tool_name: str,
    ) -> BaseTool | None:
        """
        Get a specific tool by name.
        """

        return self._tools.get(
            tool_name
        )

    def get_all(self) -> list[BaseTool]:
        """
        Return all registered tools.
        """

        return list(
            self._tools.values()
        )

    def has(
        self,
        tool_name: str,
    ) -> bool:
        """
        Check whether a tool is registered.
        """

        return tool_name in self._tools

    def clear(self) -> None:
        """
        Remove all registered tools.
        """

        self._tools.clear()


def get_default_tool_registry() -> ToolRegistry:
    """
    Returns a pre-configured ToolRegistry containing all standard Poovi tools.
    """
    from app.tools.knowledge_tool import KnowledgeTool
    from app.tools.memory_tool import MemoryTool
    from app.tools.identity_tool import IdentityTool
    from app.tools.planner_tool import PlannerTool

    registry = ToolRegistry()
    registry.register(KnowledgeTool())
    registry.register(MemoryTool())
    registry.register(IdentityTool())
    registry.register(PlannerTool())
    return registry