from app.models.memory import Memory


class MemoryScorer:

    def score(
        self,
        memory: Memory,
        message: str,
    ) -> float:
        """
        Calculate a relevance score for a memory.

        Current version:
        - importance_score
        - pinned memories

        Future versions will include:
        - semantic similarity
        - recency
        - frequency
        - confidence
        """

        score = float(getattr(memory, "importance_score", 3) or 3)

        if getattr(memory, "is_pinned", False):
            score += 5

        return score
