from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.security.dependencies import get_current_user

from app.brain.engine import BrainEngine
from app.services.brain.brain_service import BrainService

router = APIRouter(
    prefix="/brain",
    tags=["Brain"],
)

brain_engine = BrainEngine()


@router.get("")
async def get_brain(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    # Check if a snapshot already exists
    snapshot = BrainService.get(
        db=db,
        user=user,
    )

    # Return cached snapshot if available
    if snapshot:
        return snapshot.snapshot

    # Otherwise build the brain
    brain = await brain_engine.build(
        db=db,
        user=user,
        latest_message="",
    )

    return brain