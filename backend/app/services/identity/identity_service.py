from app.repositories.user_identity_repository import (
    UserIdentityRepository,
)


class IdentityService:

    @staticmethod
    def update_identity(
        db,
        user,
        analysis,
    ):

        if not analysis.should_update:
            return

        for trait in analysis.traits:

            UserIdentityRepository.upsert(
                db=db,
                user_id=user.id,
                trait=trait.trait,
                value=trait.value,
                confidence=trait.confidence,
            )