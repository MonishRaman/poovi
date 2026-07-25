from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID, JSONB

from app.database.base import Base
from app.models.base_model import BaseModel


class BrainSnapshot(Base, BaseModel):
    __tablename__ = "brain_snapshots"

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
        unique=True,
    )

    version = Column(
    String(20),
    nullable=False,
    default="v1",
    )

    snapshot = Column(
        JSONB,
        nullable=False,
    )