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

        clean_text = response.strip()
        if "```json" in clean_text:
            clean_text = clean_text.split("```json", 1)[1].split("```", 1)[0].strip()
        elif "```" in clean_text:
            clean_text = clean_text.split("```", 1)[1].split("```", 1)[0].strip()

        start = clean_text.find("{")
        end = clean_text.rfind("}")
        if start != -1 and end != -1:
            clean_text = clean_text[start : end + 1]

        data = {}
        try:
            data = json.loads(clean_text)
        except Exception:
            try:
                import ast
                data = ast.literal_eval(clean_text)
            except Exception:
                data = {}

        return CognitiveAnalysis(**data) if isinstance(data, dict) else CognitiveAnalysis()