from app.engines.cognition.analyzer import CognitiveAnalyzer
from app.engines.cognition.validators import CognitiveValidator
from app.engines.cognition.normalizer import CognitiveNormalizer
from app.engines.cognition.confidence import ConfidenceEngine


class CognitivePipeline:

    def __init__(self):
        self.analyzer = CognitiveAnalyzer()

    async def analyze(
        self,
        message: str,
    ):

        analysis = await self.analyzer.analyze(message)

        # Validate
        analysis = CognitiveValidator.validate(analysis)

        # Normalize Categories
        if analysis.memory.category:
            analysis.memory.category = (
                CognitiveNormalizer.normalize_category(
                    analysis.memory.category
                )
            )

        if analysis.goal.category:
            analysis.goal.category = (
                CognitiveNormalizer.normalize_category(
                    analysis.goal.category
                )
            )

        # Confidence
        confidence = ConfidenceEngine.calculate(
            analysis
        )

        return analysis, confidence