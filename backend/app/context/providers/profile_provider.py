from app.context.models.context_item import ContextItem
from app.context.models.profile_context import ProfileContext
from app.context.providers.base import BaseContextProvider


class ProfileProvider(BaseContextProvider):

    async def get_context(
        self,
        db,
        user,
        conversation_id,
        message: str,
    ):
        if user is None:
            return []

        profile = ProfileContext(
            name=getattr(user, "name", None),
            username=getattr(user, "username", None),
            email=getattr(user, "email", None),
            institution=getattr(user, "institution", None),
            department=getattr(user, "department", None),
            semester=getattr(user, "semester", None),
            skills=getattr(user, "skills", []),
            career_goal=getattr(user, "career_goal", None),
            preferred_language=getattr(user, "preferred_language", None),
            timezone=getattr(user, "timezone", None),
        )

        return [
            ContextItem(
                source="profile",
                data=profile,
                score=0.95,
                priority=100,
            )
        ]