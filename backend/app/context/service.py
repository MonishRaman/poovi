from app.context.builder import ContextBuilder
from app.context.keywords import KeywordExtractor
from app.context.ranker import ContextRanker
from app.context.retriever import ContextRetriever


class ContextService:

    @staticmethod
    def build_context(
        db,
        user_id,
        user_message: str,
    ):

        keywords = KeywordExtractor.extract(
            user_message
        )

        memories = ContextRetriever.retrieve(
            db,
            user_id,
            keywords,
        )

        ranked = ContextRanker.rank(
            memories,
            keywords,
        )

        context = ContextBuilder.build(
            ranked
        )

        print("\n" + "=" * 60)
        print("POOVI CONTEXT")
        print("=" * 60)
        print(context)
        print("=" * 60 + "\n")

        return context