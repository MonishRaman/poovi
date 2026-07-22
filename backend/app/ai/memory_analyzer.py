import re


class MemoryAnalyzer:

    @staticmethod
    def analyze(text: str):
        """
        Analyze raw user input and infer memory metadata.
        """

        category = "Personal"
        memory_type = "Fact"
        importance_level = "medium"
        importance_score = 3
        tags = []

        lower = text.lower()

        # Career
        if any(word in lower for word in ["google", "interview", "job", "career"]):
            category = "Career"
            memory_type = "Goal"
            importance_level = "high"
            importance_score = 9
            tags.extend(["Career"])

        # Academic
        elif any(word in lower for word in ["exam", "semester", "assignment", "college"]):
            category = "Academic"
            memory_type = "Event"
            importance_level = "medium"
            importance_score = 5
            tags.extend(["Academic"])

        # Health
        elif any(word in lower for word in ["doctor", "medicine", "hospital", "health"]):
            category = "Health"
            memory_type = "Fact"
            importance_level = "high"
            importance_score = 9
            tags.extend(["Health"])

        # Extract capitalized words as simple tags
        words = re.findall(r"\b[A-Z][a-zA-Z]+\b", text)
        tags.extend(words)

        return {
            "category": category,
            "memory_type": memory_type,
            "importance_level": importance_level,
            "importance_score": importance_score,
            "tags": list(set(tags)),
        }