import asyncio

from app.tools.knowledge_tool import KnowledgeTool
from app.tools.registry import ToolRegistry
from app.tools.orchestrator import ToolOrchestrator


async def main():

    registry = ToolRegistry()

    knowledge_tool = KnowledgeTool()

    registry.register(
        knowledge_tool
    )

    orchestrator = ToolOrchestrator(
        registry=registry
    )

    print("=" * 60)
    print("KNOWLEDGE TOOL TEST")
    print("=" * 60)

    print(
        "Tool name:",
        knowledge_tool.name,
    )

    print(
        "Description:",
        knowledge_tool.description,
    )

    print("=" * 60)

    messages = [
        "Explain FCFS according to my notes.",
        "What does my uploaded document say about scheduling?",
        "Search my documents for CPU scheduling.",
        "Find this topic in my PDF.",
        "Explain FCFS scheduling.",
        "What is my name?",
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