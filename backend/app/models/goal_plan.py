from sqlalchemy import Column, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database.base import Base
from app.models.base_model import BaseModel


class GoalPlan(Base, BaseModel):
    __tablename__ = "goal_plans"

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
    )

    goal_id = Column(
        UUID(as_uuid=True),
        ForeignKey("goals.id"),
        nullable=False,
    )

    vision = Column(Text)

    strategy = Column(Text)

    estimated_duration_months = Column(Integer)

    goal = relationship(
        "Goal",
        back_populates="plans",
    )

    milestones = relationship(
        "Milestone",
        back_populates="plan",
        cascade="all, delete-orphan",
    )