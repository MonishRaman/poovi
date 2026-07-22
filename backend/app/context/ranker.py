from app.context.scorer import ContextScorer


class ContextRanker:

    @staticmethod
    def rank(memories, keywords):

        scored = []

        for memory in memories:

            score = ContextScorer.score(
                memory,
                keywords,
            )

            scored.append(
                (score, memory)
            )

        scored.sort(
            key=lambda x: x[0],
            reverse=True,
        )

        return [
            memory
            for score, memory in scored
        ]