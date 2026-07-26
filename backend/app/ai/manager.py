from app.ai.orchestrator import AIOrchestrator
from app.ai.models.request import AIRequest


class AIManager:

    def __init__(self):
        self.orchestrator = AIOrchestrator()

    async def generate_text(
        self,
        system_prompt: str,
        user_prompt: str,
        provider: str | None = None,
        temperature: float = 0.2,
        max_tokens: int = 2048,
    ) -> str:

        request = AIRequest(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            provider=provider,
            temperature=temperature,
            max_tokens=max_tokens,
        )

        response = await self.orchestrator.generate(request)

        return response.content