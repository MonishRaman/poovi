from app.chat.service import ChatService
from app.core.logger import logger

from app.engines.cognition.pipeline import CognitivePipeline
from app.engines.decision.decision_engine import DecisionEngine

from app.services.context.context_service import ContextService
from app.services.conversation.conversation_service import ConversationService


class ConversationEngine:

    def __init__(self):

        self.chat_service = ChatService()

        self.cognition = CognitivePipeline()

        self.decision = DecisionEngine()

    async def process(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ):
        try:
            # Auto-create conversation if none provided or user access invalid
            if not conversation_id or not ConversationService.validate_user_access(db, conversation_id, user.id):
                conversation = ConversationService.create_conversation(
                    db=db,
                    user=user,
                    title=message[:30] if message else "New Chat",
                )
                conversation_id = conversation.id

            # Save user message
            ConversationService.add_message(
                db=db,
                conversation_id=conversation_id,
                role="user",
                content=message,
            )

            # Build Context
            context = await ContextService.build_context(
                db=db,
                user=user,
                conversation_id=conversation_id,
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

            # Save assistant message
            if response:
                ConversationService.add_message(
                    db=db,
                    conversation_id=conversation_id,
                    role="assistant",
                    content=response,
                )

            return {
                "response": response,
                "conversation_id": conversation_id,
            }
        except Exception as e:
            db.rollback()
            print("ENGINE ERROR:", repr(e))
            logger.exception(f"ENGINE ERROR: {e}")
            raise