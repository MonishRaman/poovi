from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class UserProfileBase(BaseModel):
    institution: str | None = None
    department: str | None = None
    semester: int | None = None
    graduation_year: int | None = None

    career_goal: str | None = None

    skills: str | None = None

    interests: str | None = None

    bio: str | None = None

    learning_style: str | None = None

    study_hours: str | None = None

    preferred_language: str | None = None

    timezone: str | None = None


class UserProfileCreate(UserProfileBase):
    pass


class UserProfileUpdate(UserProfileBase):
    pass


class UserProfileResponse(UserProfileBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)