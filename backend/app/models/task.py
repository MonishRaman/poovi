from sqlalchemy import (
    Boolean,
    Column,
    Float,
    ForeignKey,
    String,
    Text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database.base import Base
from app.models.base_model import BaseModel


class Task(Base, BaseModel):
    __tablename__ = "tasks"

    milestone_id = Column(
        UUID(as_uuid=True),
        ForeignKey("milestones.id"),
    )

    title = Column(String(255))

    description = Column(Text)

    estimated_hours = Column(Float)

    completed = Column(
        Boolean,
        default=False,
    )

    milestone = relationship(
        "Milestone",
        back_populates="tasks",
    )