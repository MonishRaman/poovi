from sqlalchemy import (
    Column,
    String,
    Text,
    Integer,
    Boolean,
    ForeignKey,
    DateTime,
)
from sqlalchemy.dialects.postgresql import UUID, ARRAY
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
        String(20),
        default="Active",
    )

    priority = Column(
        String(20),
        default="Medium",
    )

    progress = Column(
        Integer,
        default=0,
    )

    start_date = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    due_date = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    is_pinned = Column(
        Boolean,
        default=False,
    )

    tags = Column(
        ARRAY(String),
        default=list,
    )

    user = relationship(
        "User",
    )
