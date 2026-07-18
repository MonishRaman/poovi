from sqlalchemy.orm import Session

from app.models.user_profile import UserProfile
from app.schemas.user_profile import UserProfileCreate


class UserProfileRepository:

    @staticmethod
    def get_by_user_id(db: Session, user_id):

        return (
            db.query(UserProfile)
            .filter(UserProfile.user_id == user_id)
            .first()
        )

    @staticmethod
    def create(db: Session, user_id, profile: UserProfileCreate):

        db_profile = UserProfile(
            user_id=user_id,
            **profile.model_dump()
        )

        db.add(db_profile)
        db.commit()
        db.refresh(db_profile)

        return db_profile

    @staticmethod
    def update(db: Session, profile, data):

        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(profile, key, value)

        db.commit()
        db.refresh(profile)

        return profile