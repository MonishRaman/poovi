from sqlalchemy import (
    Column,
    String,
    Text,
    Integer,
    DateTime,
    ForeignKey,
)

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database.base import Base
from app.models.base_model import BaseModel


class Goal(Base, BaseModel):
    __tablename__ = "goals"

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
    )

    title = Column(
        String(255),
        nullable=False,
    )

    description = Column(
        Text,
        nullable=True,
    )

    category = Column(
        String(50),
        nullable=False,
    )

    status = Column(
        String(30),
        default="Active",
    )

    priority = Column(
        String(30),
        default="Medium",
    )

    progress = Column(
        Integer,
        default=0,
    )

    target_date = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    user = relationship(
        "User",
        back_populates="goals",
    )

    plans = relationship(
        "GoalPlan",
        back_populates="goal",
        cascade="all, delete-orphan",
    )