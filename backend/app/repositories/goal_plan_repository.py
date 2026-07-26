from sqlalchemy.orm import Session

from app.models.goal_plan import GoalPlan


class GoalPlanRepository:

    @staticmethod
    def create(
        db: Session,
        plan: GoalPlan,
    ):

        db.add(plan)
        db.commit()
        db.refresh(plan)

        return plan

    @staticmethod
    def get_by_goal(
        db: Session,
        goal_id,
    ):

        return (
            db.query(GoalPlan)
            .filter(
                GoalPlan.goal_id == goal_id
            )
            .first()
        )

    @staticmethod
    def get_by_user(
        db: Session,
        user_id,
    ):

        return (
            db.query(GoalPlan)
            .filter(
                GoalPlan.user_id == user_id
            )
            .all()
        )

    @staticmethod
    def get_user_plans(
        db,
        user_id,
    ):
        return (
            db.query(GoalPlan)
            .filter(
                GoalPlan.user_id == user_id
            )
            .all()
        )

    @staticmethod
    def delete(
        db: Session,
        plan,
    ):

        db.delete(plan)
        db.commit()