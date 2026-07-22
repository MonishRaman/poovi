from sqlalchemy.orm import Session

from app.models.memory import Memory
from app.schemas.memory import MemoryCreate, MemoryUpdate

from sqlalchemy import or_
from app.models.memory import Memory

class MemoryRepository:

    @staticmethod
    def create(db: Session, user_id, memory: MemoryCreate):

        db_memory = Memory(
            user_id=user_id,
            **memory.model_dump()
        )

        db.add(db_memory)
        db.commit()
        db.refresh(db_memory)

        return db_memory

    @staticmethod
    def get_all(db: Session, user_id):

        return (
            db.query(Memory)
            .filter(Memory.user_id == user_id)
            .order_by(Memory.created_at.desc())
            .all()
        )

    @staticmethod
    def get_by_id(db: Session, user_id, memory_id):

        return (
            db.query(Memory)
            .filter(
                Memory.id == memory_id,
                Memory.user_id == user_id
            )
            .first()
        )

    @staticmethod
    def update(db: Session, memory, data: MemoryUpdate):

        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(memory, key, value)

        db.commit()
        db.refresh(memory)

        return memory

    @staticmethod
    def delete(db: Session, memory):

        db.delete(memory)
        db.commit()

    @staticmethod
    def search_by_keywords(db, user_id, keywords: list[str]):

        if not keywords:
            return []

        query = db.query(Memory).filter(
            Memory.user_id == user_id
        )

        conditions = []

        for keyword in keywords:
            conditions.append(
                Memory.title.ilike(f"%{keyword}%")
            )
            conditions.append(
                Memory.content.ilike(f"%{keyword}%")
            )
            conditions.append(
                Memory.category.ilike(f"%{keyword}%")
            )

        return (
            query
            .filter(or_(*conditions))
            .all()
        )


    @staticmethod
    def get_recent(db, user_id, limit=10):

        return (
            db.query(Memory)
            .filter(Memory.user_id == user_id)
            .order_by(Memory.created_at.desc())
            .limit(limit)
            .all()
        )


    @staticmethod
    def get_high_importance(db, user_id):

        return (
            db.query(Memory)
            .filter(
                Memory.user_id == user_id,
                Memory.importance_level == "high"
            )
            .all()
        )

        