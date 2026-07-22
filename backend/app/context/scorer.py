from datetime import datetime, timezone


class ContextScorer:

    @staticmethod
    def score(memory, keywords):

        score = 0

        # -------------------------
        # Importance
        # -------------------------
        importance_score = memory.importance_score or 3

        score += importance_score

        # -------------------------
        # Keyword Matches
        # -------------------------
        text = (
            f"{memory.title} "
            f"{memory.content} "
            f"{memory.category}"
        ).lower()

        matches = 0

        for keyword in keywords:
            if keyword.lower() in text:
                matches += 1

        score += matches * 3

        # -------------------------
        # Recency
        # -------------------------
        age_days = (
            datetime.now(timezone.utc)
            - memory.created_at
        ).days

        if age_days <= 1:
            score += 5

        elif age_days <= 7:
            score += 3

        elif age_days <= 30:
            score += 1

        return score