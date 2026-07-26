from app.ai.manager import AIManager

from app.engines.planner.builder import PlannerBuilder
from app.engines.planner.models import GoalPlanModel
from app.engines.planner.prompts import PLANNER_SYSTEM_PROMPT


class PlannerEngine:

    def __init__(self):
        self.ai = AIManager()

    async def generate_plan(
        self,
        brain,
        goal,
    ):

        prompt = PlannerBuilder.build(
            brain=brain,
            goal=goal,
        )

        response = await self.ai.generate_text(
            system_prompt=PLANNER_SYSTEM_PROMPT,
            user_prompt=prompt,
        )

        return GoalPlanModel.model_validate_json(response)