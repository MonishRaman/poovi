from app.context.models.context_item import ContextItem
from app.context.providers.base import BaseContextProvider
from app.repositories.brain_repository import BrainRepository


class BrainProvider(BaseContextProvider):

    async def get_context(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ):
        if not user or not db:
            return []

        user_id = getattr(user, "id", user)
        try:
            brain = BrainRepository.get(db, user_id)
            if not brain or not brain.snapshot:
                return []

            return [
                ContextItem(
                    source="brain",
                    data=brain.snapshot,
                    score=0.75,
                    priority=50,
                )
            ]
        except Exception:
            return []