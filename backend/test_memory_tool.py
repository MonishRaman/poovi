import asyncio

from app.tools.memory_tool import MemoryTool
from app.tools.registry import ToolRegistry
from app.tools.orchestrator import ToolOrchestrator


async def main():

    registry = ToolRegistry()

    memory_tool = MemoryTool()

    registry.register(
        memory_tool
    )

    orchestrator = ToolOrchestrator(
        registry=registry
    )

    print("=" * 60)
    print("MEMORY TOOL TEST")
    print("=" * 60)

    print(
        "Tool name:",
        memory_tool.name,
    )

    print(
        "Description:",
        memory_tool.description,
    )

    print("=" * 60)

    messages = [
        "What do you remember about me?",
        "Do you remember what I told you?",
        "What are my memories?",
        "Do you recall my preferences?",
        "Explain FCFS scheduling",
    ]

    for message in messages:

        tool = await orchestrator.find_tool(
            message=message,
        )

        print(
            f"Message: {message}"
        )

        if tool:

            print(
                f"Selected tool: {tool.name}"
            )

        else:

            print(
                "Selected tool: None"
            )

        print("-" * 60)


if __name__ == "__main__":
    asyncio.run(main())