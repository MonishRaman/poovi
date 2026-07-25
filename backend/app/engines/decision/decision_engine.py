from app.services.memory.memory_service import MemoryService
from app.services.goal.goal_service import GoalService
from app.engines.identity.engine import IdentityEngine


class DecisionEngine:

    def __init__(self):
        self.identity_engine = IdentityEngine()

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

            GoalService.create_goal(
                db=db,
                user=user,
                goal=analysis.goal,
            )

        # -----------------------------
        # Update Identity
        # -----------------------------
        await self.identity_engine.process(
            db=db,
            user=user,
            message=message,   # <-- Original user message
        )