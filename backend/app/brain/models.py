from pydantic import BaseModel, Field, ConfigDict


class BrainSection(BaseModel):
    items: list[str] = Field(default_factory=list)
    confidence: float = 0.0


class BrainProfile(BaseModel):

    identity: BrainSection = Field(default_factory=BrainSection)

    personality: BrainSection = Field(default_factory=BrainSection)

    ambitions: BrainSection = Field(default_factory=BrainSection)

    skills: BrainSection = Field(default_factory=BrainSection)

    interests: BrainSection = Field(default_factory=BrainSection)

    preferences: BrainSection = Field(default_factory=BrainSection)

    work_style: BrainSection = Field(default_factory=BrainSection)

    learning_style: BrainSection = Field(default_factory=BrainSection)

    communication_style: BrainSection = Field(default_factory=BrainSection)

    current_focus: BrainSection = Field(default_factory=BrainSection)

    model_config = ConfigDict(extra="ignore")