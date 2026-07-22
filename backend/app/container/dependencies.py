from functools import lru_cache

from app.ai.manager import AIManager
from app.services.memory.memory_service import MemoryService
from app.services.context.context_service import ContextService


@lru_cache
def get_ai_manager():

    return AIManager()


@lru_cache
def get_memory_service():

    return MemoryService()


@lru_cache
def get_context_service():

    return ContextService()