from app.models.goal_plan import GoalPlan
from app.models.milestone import Milestone
from app.models.task import Task

from app.repositories.goal_plan_repository import GoalPlanRepository
from app.engines.planner.engine import PlannerEngine


class PlannerService:

    def __init__(self):

        self.engine = PlannerEngine()

    async def create_plan(
        self,
        db,
        user,
        goal,
        brain,
    ):

        existing = GoalPlanRepository.get_by_goal(
            db,
            goal.id,
        )

        if existing:
            return existing

        generated = await self.engine.generate_plan(
            brain,
            goal,
        )

        plan = GoalPlan(
            user_id=user.id,
            goal_id=goal.id,
            vision=generated.vision,
            strategy=generated.strategy,
            estimated_duration_months=generated.estimated_duration_months,
        )

        plan = GoalPlanRepository.create(
            db,
            plan,
        )

        for milestone_data in generated.milestones:

            milestone = Milestone(
                plan_id=plan.id,
                title=milestone_data.title,
                description=milestone_data.description,
                target_date=milestone_data.target_date,
            )

            db.add(milestone)
            db.flush()

            for task_data in milestone_data.tasks:

                task = Task(
                    milestone_id=milestone.id,
                    title=task_data.title,
                    description=task_data.description,
                    estimated_hours=task_data.estimated_hours,
                )

                db.add(task)

        db.commit()

        return plan