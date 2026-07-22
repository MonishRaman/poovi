from app.container.dependencies import get_ai_manager


class ChatService:

    def __init__(self):

        self.ai = get_ai_manager()

    async def generate(
        self,
        message: str,
        context: str = "",
    ):

        prompt = f"""
You are Poovi.

Relevant User Context:

{context}

Current User Message:

{message}

Respond naturally while using the user's stored memories whenever they are relevant.
"""

        response = await self.ai.generate_text(
            system_prompt="",
            user_prompt=prompt,
        )

        return response