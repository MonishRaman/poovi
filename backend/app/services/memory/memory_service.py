from app.repositories.memory_repository import MemoryRepository
from app.schemas.memory import MemoryCreate


class MemoryService:

    @staticmethod
    def create_memory(
        db,
        user,
        memory,
    ):

        memory_data = MemoryCreate(
            title=memory.title,
            content=memory.content,
            category=memory.category,
            importance_level=memory.importance_level,
            importance_score=memory.importance_score,
            memory_type="Fact",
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