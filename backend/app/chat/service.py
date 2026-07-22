from app.ai.manager import AIManager
from app.chat.prompts import SYSTEM_PROMPT


class ChatService:

    @staticmethod
    async def chat(message: str):

        manager = AIManager()

        response = await manager.generate(
            SYSTEM_PROMPT,
            message,
        )

        return response