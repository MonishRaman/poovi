from datetime import date
from pydantic import BaseModel, Field


class TaskModel(BaseModel):
    title: str
    description: str = ""
    estimated_hours: float = 0.0
    completed: bool = False


class MilestoneModel(BaseModel):
    title: str
    description: str = ""
    target_date: date | None = None
    tasks: list[TaskModel] = Field(default_factory=list)


class GoalPlanModel(BaseModel):
    goal_title: str
    vision: str
    strategy: str
    estimated_duration_months: int
    milestones: list[MilestoneModel] = Field(default_factory=list)