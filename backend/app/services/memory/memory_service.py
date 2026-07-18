from app.ai.memory_analyzer import MemoryAnalyzer
from app.repositories.memory_repository import MemoryRepository


class MemoryService:

    @staticmethod
    def create_memory(db, user, memory):
        analysis = MemoryAnalyzer.analyze(memory.content)

        memory = memory.model_copy(update=analysis)

        return MemoryRepository.create(
            db,
            user.id,
            memory
        )

    @staticmethod
    def get_memories(db, user):
        return MemoryRepository.get_all(
            db,
            user.id
        )

    @staticmethod
    def get_memory(db, user, memory_id):
        return MemoryRepository.get_by_id(
            db,
            user.id,
            memory_id
        )

    @staticmethod
    def update_memory(db, user, memory_id, data):

        memory = MemoryRepository.get_by_id(
            db,
            user.id,
            memory_id
        )

        if memory is None:
            raise ValueError("Memory not found")

        return MemoryRepository.update(
            db,
            memory,
            data
        )

    @staticmethod
    def delete_memory(db, user, memory_id):

        memory = MemoryRepository.get_by_id(
            db,
            user.id,
            memory_id
        )

        if memory is None:
            raise ValueError("Memory not found")

        MemoryRepository.delete(
            db,
            memory
        )