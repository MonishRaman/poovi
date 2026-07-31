from app.context.models.context_item import ContextItem
from app.context.providers.base import BaseContextProvider


class BrainProvider(BaseContextProvider):

    async def get_context(
        self,
        db,
        user,
        message: str,
    ):
        return []