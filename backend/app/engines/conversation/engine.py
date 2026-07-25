from app.context.service import ContextService
from app.chat.service import ChatService

from app.engines.cognition.analyzer import CognitiveAnalyzer
from app.engines.decision.decision_engine import DecisionEngine


class ConversationEngine:

    def __init__(self):

        self.chat_service = ChatService()
        self.cognition = CognitiveAnalyzer()
        self.decision = DecisionEngine()

    async def process(
        self,
        user,
        db,
        message: str,
    ):

        # -----------------------------
        # Step 1 : Build Context
        # -----------------------------
        context = ContextService.build_context(
            db=db,
            user_id=user.id,
            user_message=message,
        )

        # -----------------------------
        # Step 2 : Cognitive Analysis
        # -----------------------------
        analysis = await self.cognition.analyze(
            message
        )

        # -----------------------------
        # Step 3 : Save Memory / Goals
        # -----------------------------
        await self.decision.process(
            db=db,
            user=user,
            analysis=analysis,
        )

        # -----------------------------
        # Step 4 : Generate AI Response
        # -----------------------------
        response = await self.chat_service.generate(
            message=message,
            context=context,
        )

        # -----------------------------
        # Step 5 : Return Response
        # -----------------------------
        return response