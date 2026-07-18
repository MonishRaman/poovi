from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.memory import (
    MemoryCreate,
    MemoryUpdate,
    MemoryResponse,
)
from app.security.dependencies import get_current_user
from app.services.memory.memory_service import MemoryService

router = APIRouter(
    prefix="/api/v1/memories",
    tags=["Memory"],
)


@router.post(
    "",
    response_model=MemoryResponse,
)
def create_memory(
    memory: MemoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return MemoryService.create_memory(
        db,
        current_user,
        memory,
    )


@router.get(
    "",
    response_model=list[MemoryResponse],
)
def get_memories(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return MemoryService.get_memories(
        db,
        current_user,
    )


@router.get(
    "/{memory_id}",
    response_model=MemoryResponse,
)
def get_memory(
    memory_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    memory = MemoryService.get_memory(
        db,
        current_user,
        memory_id,
    )

    if memory is None:
        raise HTTPException(
            status_code=404,
            detail="Memory not found",
        )

    return memory


@router.put(
    "/{memory_id}",
    response_model=MemoryResponse,
)
def update_memory(
    memory_id: UUID,
    data: MemoryUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return MemoryService.update_memory(
            db,
            current_user,
            memory_id,
            data,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


@router.delete(
    "/{memory_id}",
)
def delete_memory(
    memory_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        MemoryService.delete_memory(
            db,
            current_user,
            memory_id,
        )

        return {
            "message": "Memory deleted successfully"
        }

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )