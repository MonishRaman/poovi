from app.ai.memory_analyzer import MemoryAnalyzer
from app.database.session import SessionLocal
from app.repositories.memory_repository import MemoryRepository
from app.schemas.memory import MemoryCreate


class MemoryService:

    @staticmethod
    def create_memory(*args, **kwargs):
        if args and len(args) == 3 and not kwargs:
            db, user, memory = args

            analysis = MemoryAnalyzer.analyze(memory.content)

            memory = memory.model_copy(update=analysis)

            return MemoryRepository.create(
                db,
                user.id,
                memory
            )

        user_id = kwargs["user_id"]
        category = kwargs["category"]
        title = kwargs["title"]
        content = kwargs["content"]
        importance_level = kwargs.get("importance_level", "medium")
        importance_score = kwargs.get("importance_score", 3)

        memory = MemoryCreate(
            title=title,
            content=content,
            category=category,
            importance_level=importance_level,
            importance_score=importance_score,
            memory_type="Fact",
        )

        db = SessionLocal()

        try:
            return MemoryRepository.create(
                db,
                user_id,
                memory,
            )

        finally:
            db.close()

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