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

        clean_response = response.strip()
        if clean_response.startswith("```"):
            clean_response = clean_response.split("\n", 1)[1] if "\n" in clean_response else clean_response
            if clean_response.endswith("```"):
                clean_response = clean_response.rsplit("```", 1)[0]
            clean_response = clean_response.strip()

        return GoalPlanModel.model_validate_json(clean_response)