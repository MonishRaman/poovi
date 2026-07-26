from sqlalchemy import Column
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import Text

from sqlalchemy.dialects.postgresql import UUID
from pgvector.sqlalchemy import Vector

from app.database.base import Base
from app.models.base_model import BaseModel


class DocumentChunk(Base, BaseModel):

    __tablename__ = "document_chunks"

    document_id = Column(
        UUID(as_uuid=True),
        ForeignKey("documents.id"),
    )

    chunk_index = Column(
        Integer,
    )

    text = Column(
        Text,
    )

    embedding = Column(
        Vector(768),
    )