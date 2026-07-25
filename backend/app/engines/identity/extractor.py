import json

from app.ai.manager import AIManager
from app.engines.identity.models import IdentityAnalysis
from app.engines.identity.prompts import IDENTITY_SYSTEM_PROMPT


class IdentityExtractor:

    def __init__(self):
        self.ai = AIManager()

    async def extract(
        self,
        message: str,
    ) -> IdentityAnalysis:

        prompt = f"""
Analyze this user message.

Return ONLY JSON.

Schema:

{{
    "should_update": true,
    "traits": [
        {{
            "trait": "",
            "value": "",
            "confidence": 0.95
        }}
    ]
}}

User Message:

{message}
"""

        response = await self.ai.generate_text(
            system_prompt=IDENTITY_SYSTEM_PROMPT,
            user_prompt=prompt,
        )

        response = (
            response.replace("```json", "")
            .replace("```", "")
            .strip()
        )

        data = json.loads(response)

        return IdentityAnalysis(**data)