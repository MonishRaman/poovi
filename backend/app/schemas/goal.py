from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class GoalBase(BaseModel):
    title: str
    description: str | None = None
    category: str
    status: str = "Active"
    priority: str = "Medium"
    progress: int = 0
    start_date: datetime | None = None
    due_date: datetime | None = None
    tags: list[str] = []


class GoalCreate(GoalBase):
    pass


class GoalUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    category: str | None = None
    status: str | None = None
    priority: str | None = None
    progress: int | None = None
    start_date: datetime | None = None
    due_date: datetime | None = None
    tags: list[str] | None = None


class GoalResponse(GoalBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
