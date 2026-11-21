import asyncio

from app.database.session import SessionLocal
from app.repositories.user_repository import UserRepository
from app.tools.knowledge_tool import KnowledgeTool


async def main():

    db = SessionLocal()

    try:

        user = UserRepository.get_by_email(
            db,
            "monish@gmail.com",
        )

        if user is None:

            print("User not found.")
            return

        tool = KnowledgeTool()

        result = await tool.execute(
            db=db,
            user=user,
            message="Explain deadlock according to my uploaded notes.",
        )

        print("=" * 60)
        print("KNOWLEDGE TOOL EXECUTION")
        print("=" * 60)

        print("Success:")
        print(result.success)

        print("\nTool:")
        print(result.tool_name)

        print("\nMessage:")
        print(result.message)

        print("\nResults:")

        for item in result.data or []:

            print("-" * 60)

            print(
                f"Document ID: {item['document_id']}"
            )

            print(
                f"Chunk Index: {item['chunk_index']}"
            )

            print(
                f"Text: {item['text']}"
            )

        print("=" * 60)

    finally:

        db.close()


if __name__ == "__main__":
    asyncio.run(main())