class CognitiveNormalizer:

    CATEGORY_MAP = {
        "Career": "career",
        "career": "career",
        "CAREER": "career",

        "Health": "health",
        "health": "health",

        "Education": "education",
        "education": "education",

        "Personal": "personal",
        "personal": "personal",

        "Relationship": "relationship",
        "relationship": "relationship",
    }

    @classmethod
    def normalize_category(
        cls,
        category: str | None,
    ) -> str:

        if category is None:
            return "general"

        return cls.CATEGORY_MAP.get(
            category,
            category.lower(),
        )