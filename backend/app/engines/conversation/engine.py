import json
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

            # Build Context (including knowledge RAG and sources)
            context_bundle = await ContextService.build_context_bundle(
                db=db,
                user=user,
                conversation_id=conversation_id,
                user_message=message,
            )
            context = context_bundle.formatted_prompt
            sources = context_bundle.sources

            # Cognitive Analysis
            analysis, confidence = await self.cognition.analyze(
                message
            )

            logger.info("Cognitive Analysis")
            logger.info(analysis.model_dump())
            logger.info(f"Confidence: {confidence}")

            # Decision Engine
            decision_result = await self.decision.process(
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
                "sources": sources,
                "actions": getattr(decision_result, "actions", []) if decision_result else [],
            }
        except Exception as e:
            db.rollback()
            print("ENGINE ERROR:", repr(e))
            logger.exception(f"ENGINE ERROR: {e}")
            raise

    async def process_stream(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ):
        try:
            if not conversation_id or not ConversationService.validate_user_access(db, conversation_id, user.id):
                conversation = ConversationService.create_conversation(
                    db=db,
                    user=user,
                    title=message[:30] if message else "New Chat",
                )
                conversation_id = conversation.id

            ConversationService.add_message(
                db=db,
                conversation_id=conversation_id,
                role="user",
                content=message,
            )

            context_bundle = await ContextService.build_context_bundle(
                db=db,
                user=user,
                conversation_id=conversation_id,
                user_message=message,
            )
            context = context_bundle.formatted_prompt
            sources = context_bundle.sources

            analysis, confidence = await self.cognition.analyze(message)
            decision_result = await self.decision.process(
                db=db,
                user=user,
                message=message,
                analysis=analysis,
                confidence=confidence,
            )
            actions = getattr(decision_result, "actions", []) if decision_result else []

            # First emit metadata event with sources, conversation_id, and actions
            meta_event = {
                "type": "metadata",
                "conversation_id": str(conversation_id),
                "sources": sources,
                "actions": actions,
            }
            yield f"data: {json.dumps(meta_event)}\n\n"

            # Stream response text chunks
            full_response = ""
            async for chunk in self.chat_service.generate_stream(
                message=message,
                context=context,
            ):
                full_response += chunk
                chunk_event = {"type": "chunk", "content": chunk}
                yield f"data: {json.dumps(chunk_event)}\n\n"

            # Save full assistant message
            if full_response:
                ConversationService.add_message(
                    db=db,
                    conversation_id=conversation_id,
                    role="assistant",
                    content=full_response,
                )

            done_event = {"type": "done", "conversation_id": str(conversation_id)}
            yield f"data: {json.dumps(done_event)}\n\n"

        except Exception as e:
            db.rollback()
            logger.exception("ENGINE STREAM ERROR: %s", e)
            error_event = {"type": "error", "message": str(e)}
            yield f"data: {json.dumps(error_event)}\n\n"