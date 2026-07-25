from app.engines.goals.goal_extractor import GoalExtractor
from app.services.goal.goal_service import GoalService


class GoalEngine:

    def __init__(self):
        self.extractor = GoalExtractor()

    async def process(
        self,
        user_id,
        message,
    ):

        result = await self.extractor.extract(message)

        if not result.is_goal:
            return None

        return GoalService.create_goal(
            user_id=user_id,
            title=result.title,
            description=result.description,
            category=result.category,
            priority=result.priority,
        )