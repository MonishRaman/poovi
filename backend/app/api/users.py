from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.user import UserResponse
from app.security.dependencies import get_current_user
from app.services.user.user_service import UserService

router = APIRouter(
    prefix="/api/v1/users",
    tags=["Users"],
)


@router.get(
    "/me",
    response_model=UserResponse,
)
def get_me(
    current_user=Depends(get_current_user),
):
    return current_user


@router.get(
    "/me/export",
)
def export_user_data(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Export all personal user data (conversations, memories, goals, documents metadata) in JSON format.
    """
    export = UserService.export_user_data(db=db, user=current_user)
    return JSONResponse(
        content=export,
        headers={
            "Content-Disposition": f'attachment; filename="poovi_export_{current_user.username}.json"'
        },
    )


@router.delete(
    "/me",
    status_code=status.HTTP_200_OK,
)
def delete_account(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Permanently deletes user account and cascades deletion across all personal records and files.
    """
    UserService.delete_user_account(db=db, user=current_user)
    return {"message": "Your account and all associated personal data have been permanently deleted."}
