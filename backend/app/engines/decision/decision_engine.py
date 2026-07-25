from app.services.memory.memory_service import MemoryService
from app.services.goal.goal_service import GoalService


class DecisionEngine:

    async def process(
        self,
        user_id,
        analysis,
    ):

        if analysis.memory.should_store:

            MemoryService.create_memory(
                user_id=user_id,
                title=analysis.memory.title,
                content=analysis.memory.content,
                category=analysis.memory.category,
                importance_level=analysis.memory.importance_level,
                importance_score=analysis.memory.importance_score,
            )

        if analysis.goal.is_goal:

            GoalService.create_goal(
                user_id=user_id,
                title=analysis.goal.title,
                description=analysis.goal.description,
                category=analysis.goal.category,
                priority=analysis.goal.priority,
            )