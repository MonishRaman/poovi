# import json

# from app.ai.manager import AIManager
# from app.engines.goals.goal_detector import GoalDetection


# class GoalExtractor:

#     def __init__(self):
#         self.ai = AIManager()

#     async def extract(
#         self,
#         message: str,
#     ) -> GoalDetection:

#         prompt = f"""
# You are an AI that detects whether the user has expressed a goal.

# Return ONLY valid JSON.

# Schema:

# {{
# "is_goal": true,
# "title":"",
# "description":"",
# "category":"",
# "priority":"High"
# }}

# If there is no goal:

# {{
# "is_goal":false
# }}

# User:

# {message}
# """

#         response = await self.ai.generate_text(
#             system_prompt="You detect goals.",
#             user_prompt=prompt,
#         )

#         response = response.replace("```json", "")
#         response = response.replace("```", "").strip()

#         data = json.loads(response)

#         return GoalDetection(**data)