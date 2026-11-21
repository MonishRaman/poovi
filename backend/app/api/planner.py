from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.security.dependencies import get_current_user

from app.repositories.goal_repository import GoalRepository
from app.repositories.goal_plan_repository import GoalPlanRepository
from app.repositories.task_repository import TaskRepository
from app.services.brain.brain_service import BrainService
from app.services.planner.planner_service import PlannerService

router = APIRouter(
    prefix="/planner",
    tags=["Planner"],
)

planner = PlannerService()


class TaskUpdate(BaseModel):
    completed: bool | None = None
    title: str | None = None
    description: str | None = None
    estimated_hours: float | None = None


def serialize_plan(p) -> dict:
    return {
        "id": str(p.id),
        "goal_id": str(p.goal_id),
        "vision": p.vision,
        "strategy": p.strategy,
        "estimated_duration_months": p.estimated_duration_months,
        "milestones": [
            {
                "id": str(m.id),
                "title": m.title,
                "description": m.description,
                "target_date": str(m.target_date) if m.target_date else None,
                "tasks": [
                    {
                        "id": str(t.id),
                        "title": t.title,
                        "description": t.description,
                        "estimated_hours": t.estimated_hours,
                        "completed": t.completed,
                    }
                    for t in (m.tasks or [])
                ],
            }
            for m in (p.milestones or [])
        ],
    }


@router.get("")
async def list_plans(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    plans = GoalPlanRepository.get_user_plans(
        db,
        user.id,
    )
    return [serialize_plan(p) for p in plans]


@router.post("/{goal_id}")
async def generate_plan(
    goal_id: UUID,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    goal = GoalRepository.get_by_id(
        db,
        user.id,
        goal_id,
    )

    if goal is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )

    brain = BrainService.get(
        db,
        user,
    )

    plan = await planner.create_plan(
        db=db,
        user=user,
        goal=goal,
        brain=brain.snapshot if brain else {},
    )

    return serialize_plan(plan)


@router.patch("/tasks/{task_id}")
def update_task(
    task_id: UUID,
    data: TaskUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    task = TaskRepository.get_by_id(db, task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    # Validate ownership
    if task.milestone and task.milestone.plan and task.milestone.plan.user_id != user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden",
        )

    update_fields = data.model_dump(exclude_unset=True)
    updated = TaskRepository.update(db, task, **update_fields)

    return {
        "id": str(updated.id),
        "title": updated.title,
        "completed": updated.completed,
        "estimated_hours": updated.estimated_hours,
    }
