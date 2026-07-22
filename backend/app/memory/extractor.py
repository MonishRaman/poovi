from app.ai.manager import AIManager
from app.ai.models.memory_extraction import MemoryExtraction
from app.ai.prompts.memory_extraction import MEMORY_EXTRACTION_PROMPT


class MemoryExtractor:

    def __init__(self):

        self.ai = AIManager()

    async def extract(

        self,

        message,

        response,

    ):

        prompt = f"""

User Message:

{message}

Assistant Response:

{response}

"""

        result = await self.ai.generate_json(

            system_prompt=MEMORY_EXTRACTION_PROMPT,

            user_prompt=prompt,

        )

        if result.get("importance_score") is None:

            level = result.get("importance_level", "medium")

            mapping = {
                "low": 2,
                "medium": 5,
                "high": 9,
            }

            result["importance_score"] = mapping.get(level, 5)

        if result.get("importance_level") is None:

            score = result.get("importance_score", 5)

            if score >= 8:
                result["importance_level"] = "high"

            elif score >= 4:
                result["importance_level"] = "medium"

            else:
                result["importance_level"] = "low"

        return MemoryExtraction(**result)