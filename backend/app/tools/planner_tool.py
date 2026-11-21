from app.tools.base import BaseTool
from app.tools.result import ToolResult
from app.services.goal.goal_service import GoalService
from app.services.planner.planner_service import PlannerService
from app.brain.engine import BrainEngine
from app.engines.cognition.models import GoalAnalysis
from app.core.logger import logger


class PlannerTool(BaseTool):

    def __init__(self):
        self.planner_service = PlannerService()
        self.brain_engine = BrainEngine()

    @property
    def name(self) -> str:
        return "planner"

    @property
    def description(self) -> str:
        return (
            "Creates structured goals, multi-step plans, milestones, "
            "and schedules for the user."
        )

    @property
    def permission_level(self) -> str:
        return "LOW_RISK"

    async def can_handle(
        self,
        message: str,
        context=None,
    ) -> bool:
        msg_lower = message.lower()
        triggers = [
            "create a plan",
            "make a plan",
            "plan for",
            "study plan",
            "preparation plan",
            "my goal is",
            "i want to prepare",
            "schedule for",
            "roadmap for",
            "action plan",
        ]
        return any(t in msg_lower for t in triggers)

    async def execute(
        self,
        db,
        user,
        message: str,
        context=None,
    ) -> ToolResult:
        if not user or not db:
            return ToolResult(
                success=False,
                tool_name=self.name,
                message="User or database session unavailable.",
            )

        try:
            # 1. Infer goal parameters from message
            goal_analysis = GoalAnalysis(
                is_goal=True,
                title=message[:50].strip(),
                description=message,
                category="General",
                priority="Medium",
            )

            # 2. Persist goal
            goal = GoalService.create_goal(
                db=db,
                user=user,
                goal=goal_analysis,
            )

            # 3. Build current brain snapshot
            brain = await self.brain_engine.build(
                db=db,
                user=user,
                latest_message=message,
            )

            # 4. Generate structured multi-milestone plan
            plan = await self.planner_service.create_plan(
                db=db,
                user=user,
                goal=goal,
                brain=brain,
            )

            return ToolResult(
                success=True,
                tool_name=self.name,
                data={
                    "goal_id": str(goal.id),
                    "goal_title": goal.title,
                    "plan_id": str(plan.id),
                    "vision": plan.vision,
                    "strategy": plan.strategy,
                },
                message=f"Created goal '{goal.title}' and structured action plan.",
                should_continue=True,
            )
        except Exception as e:
            logger.exception("PlannerTool execution failed: %s", e)
            return ToolResult(
                success=False,
                tool_name=self.name,
                message=f"Planner tool failed: {e}",
                should_continue=True,
            )
