from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.security.dependencies import get_current_user

from app.repositories.goal_repository import GoalRepository
from app.repositories.goal_plan_repository import GoalPlanRepository
from app.services.brain.brain_service import BrainService
from app.services.planner.planner_service import PlannerService

router = APIRouter(
    prefix="/planner",
    tags=["Planner"],
)

planner = PlannerService()


@router.get("")
async def list_plans(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    return GoalPlanRepository.get_user_plans(
        db,
        user.id,
    )


@router.post("/{goal_id}")
async def generate_plan(
    goal_id,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    goal = GoalRepository.get_by_id(
        db,
        user.id,
        goal_id,
    )

    if goal is None:
        return {"error": "Goal not found"}

    brain = BrainService.get(
        db,
        user,
    )

    plan = await planner.create_plan(
        db=db,
        user=user,
        goal=goal,
        brain=brain.snapshot,
    )

    return plan