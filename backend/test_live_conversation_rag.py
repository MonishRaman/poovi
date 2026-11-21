import asyncio

from app.database.session import SessionLocal
from app.repositories.user_repository import UserRepository
from app.engines.conversation.engine import ConversationEngine


async def main():
    db = SessionLocal()
    try:
        user = UserRepository.get_by_email(db, "monish@gmail.com")
        if not user:
            print("User not found.")
            return

        engine = ConversationEngine()
        question = "Explain deadlock according to my uploaded notes."
        print(f"Asking Poovi: '{question}'...")

        result = await engine.process(
            db=db,
            user=user,
            conversation_id=None,
            message=question,
        )

        print("\n" + "=" * 60)
        print("CONVERSATION ENGINE RESULT")
        print("=" * 60)
        print("Conversation ID:", result.get("conversation_id"))
        print("\nSources Cited:")
        for src in result.get("sources", []):
            print(f"  - Document: {src.get('filename')}, Chunk: {src.get('chunk_index')}, Similarity: {src.get('similarity')}")

        print("\nResponse:")
        print(result.get("response"))
        print("=" * 60)

    finally:
        db.close()


if __name__ == "__main__":
    asyncio.run(main())
