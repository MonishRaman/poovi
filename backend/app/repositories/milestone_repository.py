from app.models.milestone import Milestone


class MilestoneRepository:

    @staticmethod
    def create(
        db,
        milestone,
    ):

        db.add(milestone)
        db.commit()
        db.refresh(milestone)

        return milestone