from app.ai.manager import AIManager


class EmbeddingEngine:

    def __init__(self):
        self.ai = AIManager()

    async def generate_embedding(
        self,
        text: str,
    ) -> list[float]:

        return await self.ai.generate_embedding(text)