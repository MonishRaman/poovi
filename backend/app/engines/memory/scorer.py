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
        - pinned memories (+5)
        - keyword match (+3)
        """

        score = float(getattr(memory, "importance_score", 3) or 3)

        if getattr(memory, "is_pinned", False):
            score += 5

        message_lower = message.lower() if message else ""
        title = getattr(memory, "title", "") or ""
        content = getattr(memory, "content", "") or ""
        category = getattr(memory, "category", "") or ""

        for word in message_lower.split():
            if len(word) > 2 and (
                word in title.lower()
                or word in content.lower()
                or word in category.lower()
            ):
                score += 3
                break

        return score
