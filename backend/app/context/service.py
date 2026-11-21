from collections import Counter
from dataclasses import dataclass, field
from app.context.builder import ContextBuilder
from app.context.ranker import ContextRanker
from app.context.prompt_builder import PromptBuilder
from app.context.models.context_item import ContextItem
from app.core.logger import logger


@dataclass
class ContextBundle:
    formatted_prompt: str
    items: list[ContextItem] = field(default_factory=list)
    sources: list[dict] = field(default_factory=list)


class ContextService:

    @classmethod
    async def build_context_bundle(
        cls,
        db,
        user=None,
        conversation_id=None,
        user_message: str = "",
        user_id=None,
    ) -> ContextBundle:
        builder = ContextBuilder()
        ranker = ContextRanker()
        prompt_builder = PromptBuilder()

        target_user = user if user is not None else user_id

        items = await builder.build(
            db=db,
            user=target_user,
            conversation_id=conversation_id,
            message=user_message,
        )

        ranked_items = ranker.rank(items)

        formatted_context = prompt_builder.build(
            items=ranked_items,
            user_message=user_message,
        )

        # Extract sources from knowledge items
        sources = []
        for item in ranked_items:
            if item.source == "knowledge":
                chunk = item.data
                doc_id = item.metadata.get("document_id") or (chunk.get("document_id") if isinstance(chunk, dict) else str(getattr(chunk, "document_id", "")))
                filename = item.metadata.get("filename") or (chunk.get("filename") if isinstance(chunk, dict) else getattr(chunk, "filename", "Document"))
                chunk_idx = item.metadata.get("chunk_index") or (chunk.get("chunk_index") if isinstance(chunk, dict) else getattr(chunk, "chunk_index", None))
                sim = item.score or item.metadata.get("similarity", 0.0)

                sources.append(
                    {
                        "document_id": doc_id,
                        "filename": filename,
                        "chunk_index": chunk_idx,
                        "similarity": sim,
                    }
                )

        counts = Counter(item.source for item in ranked_items)

        logger.info(
            f"Context built for conversation {conversation_id}. Items count: {dict(counts)}. Sources: {len(sources)}. Prompt len: {len(formatted_context)}"
        )

        return ContextBundle(
            formatted_prompt=formatted_context,
            items=ranked_items,
            sources=sources,
        )

    @classmethod
    async def build_context(
        cls,
        db,
        user=None,
        conversation_id=None,
        user_message: str = "",
        user_id=None,
    ) -> str:
        bundle = await cls.build_context_bundle(
            db=db,
            user=user,
            conversation_id=conversation_id,
            user_message=user_message,
            user_id=user_id,
        )
        return bundle.formatted_prompt