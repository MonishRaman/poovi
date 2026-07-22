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


class Memory(Base, BaseModel):
    __tablename__ = "memories"

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
    )

    title = Column(
        String(255),
        nullable=False,
    )

    content = Column(
        Text,
        nullable=False,
    )

    category = Column(
        String(50),
        nullable=False,
    )

    importance_score = Column(
        Integer,
        default=3,
    )

    importance_level = Column(
        String(20),
        default="medium",
    )

    memory_type = Column(
        String(50),
        nullable=False,
    )

    source = Column(
        String(50),
        default="user",
    )

    tags = Column(
        ARRAY(String),
        default=list,
    )

    is_pinned = Column(
        Boolean,
        default=False,
    )

    expires_at = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    last_accessed = Column(
        DateTime(timezone=True),
        nullable=True,
    )

    user = relationship(
        "User",
        back_populates="memories",
    )