from pydantic import BaseModel


class MemoryAnalysis(BaseModel):
    should_store: bool = False
    title: str | None = None
    content: str | None = None
    category: str | None = None
    importance_score: int = 3
    importance_level: str = "medium"


class GoalAnalysis(BaseModel):
    is_goal: bool = False
    title: str | None = None
    description: str | None = None
    category: str | None = None
    priority: str = "Medium"


class EmotionAnalysis(BaseModel):
    emotion: str = "neutral"
    confidence: float = 1.0


class IntentAnalysis(BaseModel):
    intent: str = "chat"


class CognitiveAnalysis(BaseModel):
    memory: MemoryAnalysis = MemoryAnalysis()
    goal: GoalAnalysis = GoalAnalysis()
    emotion: EmotionAnalysis = EmotionAnalysis()
    intent: IntentAnalysis = IntentAnalysis()