from app.services.memory.memory_service import MemoryService
from app.services.goal.goal_service import GoalService
from app.engines.identity.engine import IdentityEngine
from app.services.planner.planner_service import PlannerService
from app.brain.engine import BrainEngine


class DecisionEngine:

    def __init__(self):
        self.identity_engine = IdentityEngine()
        self.planner_service = PlannerService()
        self.brain_engine = BrainEngine()

    async def process(
        self,
        db,
        user,
        message,
        analysis,
        confidence,
    ):

        # Ignore low-confidence analysis
        if confidence < 1.25:
            return

        # -----------------------------
        # Save Memory
        # -----------------------------
        if analysis.memory.should_store:

            MemoryService.create_memory(
                db=db,
                user=user,
                memory=analysis.memory,
            )

        # -----------------------------
        # Save Goal
        # -----------------------------
        if analysis.goal.is_goal:

            goal = GoalService.create_goal(
                db=db,
                user=user,
                goal=analysis.goal,
            )

            brain = await self.brain_engine.build(
                db=db,
                user=user,
                latest_message=message,
            )

            await self.planner_service.create_plan(
                db=db,
                user=user,
                goal=goal,
                brain=brain,
            )

        # -----------------------------
        # Update Identity
        # -----------------------------
        await self.identity_engine.process(
            db=db,
            user=user,
            message=message,   # <-- Original user message
        )