from sqlalchemy import Column, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database.base import Base
from app.models.base_model import BaseModel


class UserProfile(Base, BaseModel):
    __tablename__ = "user_profiles"

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
        unique=True,
    )

    institution = Column(String(255))
    department = Column(String(255))
    semester = Column(Integer)
    graduation_year = Column(Integer)

    career_goal = Column(Text)

    skills = Column(Text)

    interests = Column(Text)

    bio = Column(Text)

    learning_style = Column(String(100))

    study_hours = Column(String(100))

    preferred_language = Column(String(50))

    timezone = Column(String(100))

    user = relationship("User")