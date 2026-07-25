from pydantic import BaseModel


class IdentityTrait(BaseModel):
    trait: str
    value: str
    confidence: float


class IdentityAnalysis(BaseModel):
    should_update: bool = False

    traits: list[IdentityTrait] = []