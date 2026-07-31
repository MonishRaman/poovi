from sqlalchemy.orm import Session

from app.models.user_identity import UserIdentity


class UserIdentityRepository:

    @staticmethod
    def upsert(
        db: Session,
        user_id,
        trait,
        value,
        confidence,
    ):
        try:
            identity = (
                db.query(UserIdentity)
                .filter(
                    UserIdentity.user_id == user_id,
                    UserIdentity.trait == trait,
                )
                .first()
            )

            if identity:
                identity.value = value
                identity.confidence = confidence
            else:
                identity = UserIdentity(
                    user_id=user_id,
                    trait=trait,
                    value=value,
                    confidence=confidence,
                )
                db.add(identity)

            db.commit()
            db.refresh(identity)
            return identity
        except Exception as e:
            db.rollback()
            print("USER IDENTITY UPSERT ERROR:", repr(e))
            raise