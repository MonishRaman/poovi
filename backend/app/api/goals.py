from fastapi import APIRouter, Depends

from app.database.session import get_db
from app.schemas.goal import GoalCreate, GoalResponse
from app.security.dependencies import get_current_user
from app.services.goal.goal_service import GoalService

router = APIRouter(
    prefix="/goals",
    tags=["Goals"],
)


@router.post(
    "",
    response_model=GoalResponse,
)
def create_goal(
    goal: GoalCreate,
    db=Depends(get_db),
    user=Depends(get_current_user),
):

    return GoalService.create_goal(
        user_id=user.id,
        title=goal.title,
        description=goal.description,
        category=goal.category,
        priority=goal.priority,
        status=goal.status,
        progress=goal.progress,
        target_date=goal.target_date,
    )


@router.get(
    "",
    response_model=list[GoalResponse],
)
def get_goals(
    db=Depends(get_db),
    user=Depends(get_current_user),
):

    return GoalService.get_goals(
        db,
        user,
    )