from app.models.task import Task
from app.models.milestone import Milestone
from app.models.goal_plan import GoalPlan


class TaskRepository:

    @staticmethod
    def create(
        db,
        task,
    ):
        db.add(task)
        db.commit()
        db.refresh(task)
        return task

    @staticmethod
    def get_by_id(db, task_id):
        return db.query(Task).filter(Task.id == task_id).first()

    @staticmethod
    def get_pending_by_user(db, user_id, limit: int = 10):
        try:
            return (
                db.query(Task)
                .join(Milestone, Task.milestone_id == Milestone.id)
                .join(GoalPlan, Milestone.plan_id == GoalPlan.id)
                .filter(GoalPlan.user_id == user_id, Task.completed == False)
                .limit(limit)
                .all()
            )
        except Exception:
            return []

    @staticmethod
    def get_all_by_user(db, user_id):
        try:
            return (
                db.query(Task)
                .join(Milestone, Task.milestone_id == Milestone.id)
                .join(GoalPlan, Milestone.plan_id == GoalPlan.id)
                .filter(GoalPlan.user_id == user_id)
                .all()
            )
        except Exception:
            return []

    @staticmethod
    def update(db, task, **kwargs):
        for k, v in kwargs.items():
            if hasattr(task, k):
                setattr(task, k, v)
        db.commit()
        db.refresh(task)
        return task

    @staticmethod
    def delete(db, task):
        db.delete(task)
        db.commit()