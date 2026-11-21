from sqlalchemy.orm import Session
from app.repositories.goal_repository import GoalRepository
from app.schemas.goal import GoalCreate, GoalUpdate


class GoalService:

    @staticmethod
    def create_goal(
        db: Session,
        user,
        goal,
    ):
        if isinstance(goal, GoalCreate):
            goal_data = goal
        else:
            goal_data = GoalCreate(
                title=getattr(goal, "title", "Untitled Goal"),
                description=getattr(goal, "description", None),
                category=getattr(goal, "category", "General"),
                priority=getattr(goal, "priority", "Medium"),
                status=getattr(goal, "status", "Active"),
                progress=getattr(goal, "progress", 0),
                target_date=getattr(goal, "target_date", None),
            )

        return GoalRepository.create(
            db=db,
            user_id=user.id,
            goal=goal_data,
        )

    @staticmethod
    def get_goals(db: Session, user):
        return GoalRepository.get_all(
            db,
            user.id,
        )

    @staticmethod
    def get_goal(db: Session, user, goal_id):
        return GoalRepository.get_by_id(
            db,
            user.id,
            goal_id,
        )

    @staticmethod
    def update_goal(db: Session, user, goal_id, data: GoalUpdate):
        existing = GoalRepository.get_by_id(db, user.id, goal_id)
        if not existing:
            return None
        return GoalRepository.update(db, existing, data)

    @staticmethod
    def delete_goal(db: Session, user, goal_id) -> bool:
        existing = GoalRepository.get_by_id(db, user.id, goal_id)
        if not existing:
            return False
        GoalRepository.delete(db, existing)
        return True
