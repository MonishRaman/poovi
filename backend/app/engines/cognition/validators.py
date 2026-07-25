from app.engines.cognition.models import CognitiveAnalysis


class CognitiveValidator:

    @staticmethod
    def validate(
        analysis: CognitiveAnalysis,
    ) -> CognitiveAnalysis:

        # Memory

        if analysis.memory.importance_score < 1:
            analysis.memory.importance_score = 1

        if analysis.memory.importance_score > 5:
            analysis.memory.importance_score = 5

        # Goal

        if analysis.goal.priority not in (
            "Low",
            "Medium",
            "High",
            "Critical",
        ):
            analysis.goal.priority = "Medium"

        return analysis