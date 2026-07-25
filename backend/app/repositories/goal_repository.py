from sqlalchemy.orm import Session

from app.models.goal import Goal
from app.schemas.goal import GoalCreate, GoalUpdate


class GoalRepository:

    @staticmethod
    def create(
        db: Session,
        user_id,
        goal: GoalCreate,
    ):

        db_goal = Goal(
            user_id=user_id,
            **goal.model_dump(),
        )

        db.add(db_goal)
        db.commit()
        db.refresh(db_goal)

        return db_goal

    @staticmethod
    def get_all(
        db: Session,
        user_id,
    ):

        return (
            db.query(Goal)
            .filter(Goal.user_id == user_id)
            .all()
        )

    @staticmethod
    def get_by_id(
        db,
        user_id,
        goal_id,
    ):

        return (
            db.query(Goal)
            .filter(
                Goal.id == goal_id,
                Goal.user_id == user_id,
            )
            .first()
        )

    @staticmethod
    def update(
        db,
        goal,
        data: GoalUpdate,
    ):

        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(goal, key, value)

        db.commit()
        db.refresh(goal)

        return goal

    @staticmethod
    def delete(
        db,
        goal,
    ):

        db.delete(goal)
        db.commit()