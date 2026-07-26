from sqlalchemy import Column, ForeignKey, Integer, String

from sqlalchemy.dialects.postgresql import UUID

from app.database.base import Base
from app.models.base_model import BaseModel


class Document(Base, BaseModel):

    __tablename__ = "documents"

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
    )

    filename = Column(
        String(255),
        nullable=False,
    )

    title = Column(
        String(255),
        nullable=False,
    )

    file_type = Column(
        String(30),
        nullable=False,
    )

    size = Column(
        Integer,
    )

    status = Column(
        String(30),
        default="processing",
    )