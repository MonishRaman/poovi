from app.engines.memory.scorer import MemoryScorer
from app.repositories.memory_repository import MemoryRepository


class MemoryEngine:

    def __init__(self):

        self.scorer = MemoryScorer()

    async def retrieve(
        self,
        db,
        user,
        message: str,
        limit: int = 10,
    ):
        if not db or not user:
            return []

        memories = MemoryRepository.get_all(
            db,
            user.id,
        )

        ranked = []

        for memory in memories:

            score = self.scorer.score(
                memory,
                message,
            )

            ranked.append(
                (
                    score,
                    memory,
                )
            )

        ranked.sort(
            key=lambda x: x[0],
            reverse=True,
        )

        return [
            memory
            for _, memory in ranked[:limit]
        ]
