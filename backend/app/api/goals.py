from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.goal import GoalCreate, GoalUpdate, GoalResponse
from app.security.dependencies import get_current_user
from app.services.goal.goal_service import GoalService

router = APIRouter(
    prefix="/goals",
    tags=["Goals"],
)


@router.post(
    "",
    response_model=GoalResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_goal(
    goal: GoalCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    return GoalService.create_goal(
        db=db,
        user=user,
        goal=goal,
    )


@router.get(
    "",
    response_model=list[GoalResponse],
)
def get_goals(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    return GoalService.get_goals(
        db=db,
        user=user,
    )


@router.get(
    "/{goal_id}",
    response_model=GoalResponse,
)
def get_goal(
    goal_id: UUID,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    goal = GoalService.get_goal(
        db=db,
        user=user,
        goal_id=goal_id,
    )
    if not goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )
    return goal


@router.patch(
    "/{goal_id}",
    response_model=GoalResponse,
)
def update_goal(
    goal_id: UUID,
    goal_update: GoalUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    updated = GoalService.update_goal(
        db=db,
        user=user,
        goal_id=goal_id,
        data=goal_update,
    )
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )
    return updated


@router.delete(
    "/{goal_id}",
    status_code=status.HTTP_200_OK,
)
def delete_goal(
    goal_id: UUID,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    success = GoalService.delete_goal(
        db=db,
        user=user,
        goal_id=goal_id,
    )
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )
    return {"message": "Goal deleted successfully"}
