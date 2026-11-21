from dataclasses import dataclass, field
from typing import Any

from app.services.memory.memory_service import MemoryService
from app.services.goal.goal_service import GoalService
from app.engines.identity.engine import IdentityEngine
from app.services.planner.planner_service import PlannerService
from app.brain.engine import BrainEngine
from app.tools.orchestrator import ToolOrchestrator
from app.tools.registry import get_default_tool_registry
from app.core.logger import logger


@dataclass
class DecisionResult:
    actions: list[str] = field(default_factory=list)
    tool_executed: str | None = None
    tool_data: Any = None


class DecisionEngine:

    def __init__(self):
        self.identity_engine = IdentityEngine()
        self.planner_service = PlannerService()
        self.brain_engine = BrainEngine()
        self.tool_orchestrator = ToolOrchestrator(get_default_tool_registry())

    async def process(
        self,
        db,
        user,
        message,
        analysis,
        confidence,
    ) -> DecisionResult:
        result = DecisionResult()

        # Ignore low-confidence analysis for state mutations
        if confidence < 1.25:
            return result

        # -----------------------------
        # 1. Save Memory
        # -----------------------------
        if analysis.memory.should_store:
            try:
                MemoryService.create_memory(
                    db=db,
                    user=user,
                    memory=analysis.memory,
                )
                result.actions.append(f"stored_memory:{analysis.memory.title or 'fact'}")
                logger.info("DecisionEngine: Stored new memory for user %s", user.id)
            except Exception as e:
                logger.warning("Failed to store memory: %s", e)

        # -----------------------------
        # 2. Save Goal & Generate Plan
        # -----------------------------
        if analysis.goal.is_goal:
            try:
                goal = GoalService.create_goal(
                    db=db,
                    user=user,
                    goal=analysis.goal,
                )
                result.actions.append(f"created_goal:{goal.title}")

                brain = await self.brain_engine.build(
                    db=db,
                    user=user,
                    latest_message=message,
                )

                plan = await self.planner_service.create_plan(
                    db=db,
                    user=user,
                    goal=goal,
                    brain=brain,
                )
                result.actions.append(f"created_plan:{plan.id}")
                logger.info("DecisionEngine: Created goal and plan for user %s", user.id)
            except Exception as e:
                logger.warning("Failed to create goal/plan: %s", e)

        # -----------------------------
        # 3. Update Identity (only if message contains self-referential identity traits)
        # -----------------------------
        identity_triggers = [
            "i am", "i'm", "my name", "my favorite", "i work", "i study",
            "i live", "i prefer", "call me", "i like", "my passion", "my major"
        ]
        msg_lower = message.lower()
        if any(trigger in msg_lower for trigger in identity_triggers):
            try:
                await self.identity_engine.process(
                    db=db,
                    user=user,
                    message=message,
                )
                result.actions.append("updated_identity")
                logger.info("DecisionEngine: Updated identity for user %s", user.id)
            except Exception as e:
                logger.warning("Failed to update identity: %s", e)

        return result