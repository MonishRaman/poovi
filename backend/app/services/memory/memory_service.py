from app.engines.memory.engine import MemoryEngine
from app.repositories.memory_repository import MemoryRepository
from app.schemas.memory import MemoryCreate


class MemoryService:

    engine = MemoryEngine()

    @classmethod
    async def get_relevant_memories(
        cls,
        db,
        user,
        message: str,
        limit: int = 10,
    ):
        if not user or not db:
            return []
        return await cls.engine.retrieve(
            db=db,
            user=user,
            message=message,
            limit=limit,
        )

    @staticmethod
    def create_memory(
        db,
        user,
        memory,
    ):
        raw_title = getattr(memory, "title", None)
        title = raw_title if raw_title else (memory.content[:40] if getattr(memory, "content", None) else "Memory")
        raw_category = getattr(memory, "category", None)
        category = raw_category if raw_category else "general"
        raw_type = getattr(memory, "memory_type", None)
        memory_type = raw_type if raw_type else "fact"

        memory_data = MemoryCreate(
            title=title,
            content=memory.content,
            category=category,
            importance_level=getattr(memory, "importance_level", "medium") or "medium",
            importance_score=getattr(memory, "importance_score", 3) or 3,
            memory_type=memory_type,
            source=getattr(memory, "source", "user") or "user",
            tags=getattr(memory, "tags", []) or [],
        )

        return MemoryRepository.create(
            db=db,
            user_id=user.id,
            memory=memory_data,
        )

    @staticmethod
    def get_memories(db, user):
        return MemoryRepository.get_all(
            db,
            user.id,
        )

    @staticmethod
    def get_memory(db, user, memory_id):
        return MemoryRepository.get_by_id(
            db,
            user.id,
            memory_id,
        )

    @staticmethod
    def update_memory(db, user, memory_id, data):

        memory = MemoryRepository.get_by_id(
            db,
            user.id,
            memory_id,
        )

        if memory is None:
            raise ValueError("Memory not found")

        return MemoryRepository.update(
            db,
            memory,
            data,
        )

    @staticmethod
    def delete_memory(db, user, memory_id):

        memory = MemoryRepository.get_by_id(
            db,
            user.id,
            memory_id,
        )

        if memory is None:
            raise ValueError("Memory not found")

        MemoryRepository.delete(
            db,
            memory,
        )