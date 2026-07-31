from app.context.models.context_item import ContextItem
from app.context.providers.base import BaseContextProvider


class PlannerProvider(BaseContextProvider):

    async def get_context(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ):
        return []