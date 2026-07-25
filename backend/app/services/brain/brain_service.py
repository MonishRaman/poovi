from app.repositories.brain_repository import BrainRepository


class BrainService:

    @staticmethod
    def save(
        db,
        user,
        brain,
    ):

        return BrainRepository.save(
            db=db,
            user_id=user.id,
            snapshot=brain.model_dump(),
        )

    @staticmethod
    def get(
        db,
        user,
    ):

        return BrainRepository.get(
            db=db,
            user_id=user.id,
        )