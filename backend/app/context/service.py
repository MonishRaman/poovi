from collections import Counter
from app.context.builder import ContextBuilder
from app.context.ranker import ContextRanker
from app.context.prompt_builder import PromptBuilder
from app.core.logger import logger


class ContextService:

    @staticmethod
    async def build_context(
        db,
        user=None,
        conversation_id=None,
        user_message: str = "",
        user_id=None,
    ) -> str:
        builder = ContextBuilder()
        ranker = ContextRanker()
        prompt_builder = PromptBuilder()

        target_user = user if user is not None else user_id

        items = await builder.build(
            db=db,
            user=target_user,
            conversation_id=conversation_id,
            message=user_message,
        )

        ranked_items = ranker.rank(items)

        formatted_context = prompt_builder.build(
            items=ranked_items,
            user_message=user_message,
        )

        counts = Counter(item.source for item in ranked_items)

        print("\n" + "=" * 60)
        print(f"POOVI CONTEXT LOG [Conversation ID: {conversation_id}]")
        print("=" * 60)
        print("Loaded Providers & Context Counts:")
        for source, count in counts.items():
            print(f"  ✓ {source.capitalize()}: {count} item(s)")
        print(f"Prompt Length: {len(formatted_context)} chars")
        print("=" * 60)
        print(formatted_context)
        print("=" * 60 + "\n")

        logger.info(
            f"Context built for conversation {conversation_id}. Items count: {dict(counts)}. Prompt len: {len(formatted_context)}"
        )

        return formatted_context