from app.context.builder import ContextBuilder
from app.context.ranker import ContextRanker
from app.context.prompt_builder import PromptBuilder


class ContextService:

    @staticmethod
    async def build_context(
        db,
        user=None,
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
            message=user_message,
        )

        ranked_items = ranker.rank(items)

        formatted_context = prompt_builder.build(ranked_items)

        print("\n" + "=" * 60)
        print("POOVI CONTEXT")
        print("=" * 60)
        print(formatted_context)
        print("=" * 60 + "\n")

        return formatted_context