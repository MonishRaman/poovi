from sqlalchemy import Column, String, Float, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database.base import Base
from app.models.base_model import BaseModel


class UserIdentity(Base, BaseModel):
    __tablename__ = "user_identity"

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
    )

    trait = Column(
        String(100),
        nullable=False,
    )

    value = Column(
        String(255),
        nullable=False,
    )

    confidence = Column(
        Float,
        default=0.8,
    )

    user = relationship(
        "User",
        back_populates="identity_traits",
    )