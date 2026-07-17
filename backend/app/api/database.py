from fastapi import APIRouter
from sqlalchemy import text

from app.database.session import SessionLocal

router = APIRouter(
    prefix="/api/v1/database",
    tags=["Database"],
)


@router.get("/test")
def test_database():
    db = SessionLocal()

    try:
        result = db.execute(text("SELECT version();"))

        version = result.scalar()

        return {
            "status": "connected",
            "database": version,
        }

    finally:
        db.close()