from app.repositories.memory_repository import MemoryRepository


class MemoryProvider:

    @staticmethod
    def load(
        db,
        user,
    ):

        return MemoryRepository.get_all(
            db,
            user.id,
        )