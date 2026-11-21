from app.ai.models.request import AIRequest
from app.ai.orchestrator import AIOrchestrator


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

    async def generate_text_stream(
        self,
        system_prompt: str,
        user_prompt: str,
        provider: str | None = None,
        temperature: float = 0.2,
        max_tokens: int = 2048,
    ):
        request = AIRequest(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            provider=provider,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        async for chunk in self.orchestrator.generate_stream(request):
            yield chunk

    async def generate_embedding(
        self,
        text: str,
        provider: str | None = None,
    ) -> list[float]:

        return await self.orchestrator.generate_embedding(
            text=text,
            provider=provider,
        )