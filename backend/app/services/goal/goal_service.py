from app.database.session import SessionLocal
from app.repositories.goal_repository import GoalRepository
from app.schemas.goal import GoalCreate


class GoalService:

    @staticmethod
    def create_goal(*args, **kwargs):
        if args and len(args) == 3 and not kwargs:
            db, user, goal = args

            return GoalRepository.create(
                db,
                user.id,
                goal,
            )

        user_id = kwargs["user_id"]
        title = kwargs["title"]
        description = kwargs.get("description")
        category = kwargs["category"]
        status = kwargs.get("status", "Active")
        priority = kwargs.get("priority", "Medium")
        progress = kwargs.get("progress", 0)
        start_date = kwargs.get("start_date")
        due_date = kwargs.get("due_date")
        tags = kwargs.get("tags", [])

        goal = GoalCreate(
            title=title,
            description=description,
            category=category,
            status=status,
            priority=priority,
            progress=progress,
            start_date=start_date,
            due_date=due_date,
            tags=tags,
        )

        db = SessionLocal()

        try:
            return GoalRepository.create(
                db,
                user_id,
                goal,
            )

        finally:
            db.close()

    @staticmethod
    def get_goals(db, user):
        return GoalRepository.get_all(
            db,
            user.id
        )

    @staticmethod
    def get_goal(db, user, goal_id):
        return GoalRepository.get_by_id(
            db,
            user.id,
            goal_id,
        )

    @staticmethod
    def update_goal(db, user, goal_id, data):

        goal = GoalRepository.get_by_id(
            db,
            user.id,
            goal_id,
        )

        if goal is None:
            raise ValueError("Goal not found")

        return GoalRepository.update(
            db,
            goal,
            data,
        )

    @staticmethod
    def delete_goal(db, user, goal_id):

        goal = GoalRepository.get_by_id(
            db,
            user.id,
            goal_id,
        )

        if goal is None:
            raise ValueError("Goal not found")

        GoalRepository.delete(
            db,
            goal,
        )
