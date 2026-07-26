from sqlalchemy import Column, ForeignKey, Date, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database.base import Base
from app.models.base_model import BaseModel


class Milestone(Base, BaseModel):
    __tablename__ = "milestones"

    plan_id = Column(
        UUID(as_uuid=True),
        ForeignKey("goal_plans.id"),
    )

    title = Column(String(255))

    description = Column(Text)

    target_date = Column(Date)

    plan = relationship(
        "GoalPlan",
        back_populates="milestones",
    )

    tasks = relationship(
        "Task",
        back_populates="milestone",
        cascade="all, delete-orphan",
    )