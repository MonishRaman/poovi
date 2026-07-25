from app.models.brain_snapshot import BrainSnapshot


class BrainRepository:

    @staticmethod
    def get(db, user_id):

        return (
            db.query(BrainSnapshot)
            .filter(
                BrainSnapshot.user_id == user_id
            )
            .first()
        )

    @staticmethod
    def save(
        db,
        user_id,
        snapshot,
    ):

        brain = BrainRepository.get(
            db,
            user_id,
        )

        if brain is None:

            brain = BrainSnapshot(
                user_id=user_id,
                snapshot=snapshot,
            )

            db.add(brain)

        else:

            brain.snapshot = snapshot

        db.commit()

        db.refresh(brain)

        return brain