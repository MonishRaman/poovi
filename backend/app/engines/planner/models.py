from datetime import date
from pydantic import BaseModel, Field, field_validator


class TaskModel(BaseModel):
    title: str = "Task"
    description: str = ""
    estimated_hours: float = 0.0
    completed: bool = False

    @field_validator("title", mode="before")
    @classmethod
    def validate_title(cls, v):
        if not v:
            return "Task"
        return str(v)


class MilestoneModel(BaseModel):
    title: str = "Milestone"
    description: str = ""
    target_date: date | None = None
    tasks: list[TaskModel] = Field(default_factory=list)

    @field_validator("target_date", mode="before")
    @classmethod
    def validate_target_date(cls, v):
        if not v or not isinstance(v, (str, date)):
            return None
        if isinstance(v, date):
            return v
        try:
            return date.fromisoformat(str(v))
        except Exception:
            return None

    @field_validator("tasks", mode="before")
    @classmethod
    def validate_tasks(cls, v):
        if not isinstance(v, list):
            return []
        validated = []
        for item in v:
            if isinstance(item, str):
                validated.append({"title": item, "description": "", "estimated_hours": 1.0})
            elif isinstance(item, dict):
                validated.append(item)
            elif isinstance(item, TaskModel):
                validated.append(item)
        return validated


class GoalPlanModel(BaseModel):
    goal_title: str = ""
    vision: str = ""
    strategy: str = ""
    estimated_duration_months: int = 1
    milestones: list[MilestoneModel] = Field(default_factory=list)

    @field_validator("estimated_duration_months", mode="before")
    @classmethod
    def validate_duration(cls, v):
        if v is None:
            return 1
        try:
            return int(float(v))
        except (ValueError, TypeError):
            return 1
