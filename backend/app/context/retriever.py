from app.repositories.memory_repository import MemoryRepository


class ContextRetriever:

    @staticmethod
    def retrieve(
        db,
        user_id,
        keywords,
    ):

        keyword_memories = MemoryRepository.search_by_keywords(
            db,
            user_id,
            keywords,
        )

        recent = MemoryRepository.get_recent(
            db,
            user_id,
        )

        important = MemoryRepository.get_high_importance(
            db,
            user_id,
        )

        merged = {}

        for memory in keyword_memories + recent + important:
            merged[memory.id] = memory

        for memory in merged.values():
            print(
                memory.title,
                memory.importance_score,
                memory.importance_level,
            )

        return list(merged.values())