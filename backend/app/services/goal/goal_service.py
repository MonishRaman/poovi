from app.database.session import SessionLocal
from app.repositories.goal_repository import GoalRepository
from app.schemas.goal import GoalCreate


class GoalService:

    @staticmethod
    def create_goal(
        user_id,
        title,
        description=None,
        category="Personal",
        priority="Medium",
        status="Active",
        progress=0,
        target_date=None,
    ):

        db = SessionLocal()

        goal = GoalCreate(
            title=title,
            description=description,
            category=category,
            priority=priority,
            status=status,
            progress=progress,
            target_date=target_date,
        )

        try:
            return GoalRepository.create(
                db,
                user_id,
                goal,
            )

        finally:
            db.close()

    @staticmethod
    def get_goals(
        db,
        user,
    ):

        return GoalRepository.get_all(
            db,
            user.id,
        )

    @staticmethod
    def get_goal(
        db,
        user,
        goal_id,
    ):

        return GoalRepository.get_by_id(
            db,
            user.id,
            goal_id,
        )