from app.repositories.goal_repository import GoalRepository
from app.schemas.goal import GoalCreate


class GoalService:

    @staticmethod
    def create_goal(
        db,
        user,
        goal,
    ):

        goal_data = GoalCreate(
            title=goal.title,
            description=goal.description,
            category=goal.category,
            priority=goal.priority,
            status="Active",
            progress=0,
            target_date=None,
        )

        created_goal = GoalRepository.create(
            db=db,
            user_id=user.id,
            goal=goal_data,
        )

        return created_goal

    @staticmethod
    def get_goals(db, user):

        return GoalRepository.get_all(
            db,
            user.id,
        )

    @staticmethod
    def get_goal(db, user, goal_id):

        return GoalRepository.get_by_id(
            db,
            user.id,
            goal_id,
        )