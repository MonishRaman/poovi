from sqlalchemy.orm import Session

from app.models.memory import Memory
from app.schemas.memory import MemoryCreate, MemoryUpdate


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