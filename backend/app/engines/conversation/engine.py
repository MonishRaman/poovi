from app.chat.service import ChatService
from app.core.logger import logger

from app.engines.cognition.pipeline import CognitivePipeline
from app.engines.decision.decision_engine import DecisionEngine

from app.services.context.context_service import ContextService


class ConversationEngine:

    def __init__(self):

        self.chat_service = ChatService()

        self.cognition = CognitivePipeline()

        self.decision = DecisionEngine()

    async def process(
        self,
        user,
        db,
        message: str,
        conversation_id=None,
    ):

        if conversation_id is not None and user is not None:
            setattr(user, "active_conversation_id", conversation_id)

        # Build Context
        context = await ContextService.build_context(
            db=db,
            user=user,
            user_message=message,
        )

        # Cognitive Analysis
        analysis, confidence = await self.cognition.analyze(
            message
        )

        logger.info("Cognitive Analysis")
        logger.info(analysis.model_dump())
        logger.info(f"Confidence: {confidence}")

        # Decision Engine
        await self.decision.process(
            db=db,
            user=user,
            message=message,
            analysis=analysis,
            confidence=confidence,
        )

        # Generate Response
        response = await self.chat_service.generate(
            message=message,
            context=context,
        )

        return response