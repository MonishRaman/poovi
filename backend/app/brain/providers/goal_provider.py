from app.repositories.goal_repository import GoalRepository


class GoalProvider:

    @staticmethod
    def load(
        db,
        user,
    ):

        return GoalRepository.get_all(
            db,
            user.id,
        )