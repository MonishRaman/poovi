import json

from app.ai.manager import AIManager
from app.engines.cognition.models import CognitiveAnalysis
from app.engines.cognition.prompts import COGNITIVE_SYSTEM_PROMPT


class CognitiveAnalyzer:

    def __init__(self):
        self.ai = AIManager()

    async def analyze(
        self,
        message: str,
    ) -> CognitiveAnalysis:

        prompt = f"""
Analyze this user message.

Return JSON only.

Schema:

{{
    "memory": {{
        "should_store": true,
        "title": "",
        "content": "",
        "category": "",
        "importance_score": 4,
        "importance_level": "high"
    }},
    "goal": {{
        "is_goal": false,
        "title": "",
        "description": "",
        "category": "",
        "priority": "Medium"
    }},
    "emotion": {{
        "emotion": "happy",
        "confidence": 0.98
    }},
    "intent": {{
        "intent": "chat"
    }}
}}

User:

{message}
"""

        response = await self.ai.generate_text(
            system_prompt=COGNITIVE_SYSTEM_PROMPT,
            user_prompt=prompt,
        )

        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        data = json.loads(response)

        return CognitiveAnalysis(**data)