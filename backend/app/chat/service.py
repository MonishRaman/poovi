from app.container.dependencies import get_ai_manager


class ChatService:

    def __init__(self):

        self.ai = get_ai_manager()

    async def generate(
        self,
        message: str,
        context: str = "",
    ):

        system_prompt = """
You are Poovi.

You are an intelligent AI companion.

Always use the provided context when relevant.

Do not invent facts.
"""

        user_prompt = f"""
Context

{context}

User

{message}
"""

        response = await self.ai.generate_text(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
        )

        return response