from app.engines.cognition.models import CognitiveAnalysis


class ConfidenceEngine:

    @staticmethod
    def calculate(
        analysis: CognitiveAnalysis,
    ) -> float:

        score = 1.0

        if analysis.memory.should_store:
            score += 0.25

        if analysis.goal.is_goal:
            score += 0.25

        if analysis.intent.intent != "chat":
            score += 0.25

        if analysis.emotion.confidence > 0.9:
            score += 0.25

        return min(score, 2.0)