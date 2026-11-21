from app.context.models.context_item import ContextItem
from app.context.providers.base import BaseContextProvider
from app.repositories.goal_repository import GoalRepository
from app.repositories.task_repository import TaskRepository


class PlannerProvider(BaseContextProvider):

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
        items = []

        try:
            # 1. Fetch active goals
            goals = GoalRepository.get_all(db, user_id)
            active_goals = [g for g in goals if getattr(g, "status", "Active") == "Active"][:5]
            for goal in active_goals:
                items.append(
                    ContextItem(
                        source="planner",
                        data={
                            "type": "goal",
                            "title": goal.title,
                            "category": goal.category,
                            "priority": goal.priority,
                            "progress": goal.progress,
                        },
                        score=0.85,
                        priority=65,
                    )
                )

            # 2. Fetch pending tasks
            tasks = TaskRepository.get_pending_by_user(db, user_id, limit=5)
            for task in tasks:
                items.append(
                    ContextItem(
                        source="planner",
                        data={
                            "type": "task",
                            "title": task.title,
                            "description": task.description or "",
                            "estimated_hours": task.estimated_hours,
                        },
                        score=0.80,
                        priority=60,
                    )
                )
        except Exception:
            return []

        return items