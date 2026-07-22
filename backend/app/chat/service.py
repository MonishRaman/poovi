from app.container.dependencies import get_ai_manager


class ChatService:

    def __init__(self):

        self.ai = get_ai_manager()

    async def generate(
        self,
        user,
        message,
        context,
    ):

        prompt = f"""
{context}

User:

{message}
"""

        response = await self.ai.generate_text(
            system_prompt="",
            user_prompt=prompt,
        )

        return response