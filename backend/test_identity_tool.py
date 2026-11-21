import asyncio

from app.tools.identity_tool import IdentityTool
from app.tools.registry import ToolRegistry
from app.tools.orchestrator import ToolOrchestrator


async def main():

    registry = ToolRegistry()

    identity_tool = IdentityTool()

    registry.register(
        identity_tool
    )

    orchestrator = ToolOrchestrator(
        registry=registry
    )

    print("=" * 60)
    print("IDENTITY TOOL TEST")
    print("=" * 60)

    print(
        "Tool name:",
        identity_tool.name,
    )

    print(
        "Description:",
        identity_tool.description,
    )

    print("=" * 60)

    messages = [
        "Who am I?",
        "What is my name?",
        "What is my username?",
        "Tell me about myself",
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