from sqlalchemy.orm import Session

from app.models.user_identity import UserIdentity


class IdentityProvider:

    @staticmethod
    def load(
        db: Session,
        user,
    ):

        return (
            db.query(UserIdentity)
            .filter(
                UserIdentity.user_id == user.id
            )
            .all()
        )