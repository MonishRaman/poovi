from enum import Enum


class MemoryCategory(str, Enum):
    PERSONAL = "Personal"
    ACADEMIC = "Academic"
    CAREER = "Career"
    PROJECT = "Project"
    HEALTH = "Health"
    FINANCE = "Finance"
    KNOWLEDGE = "Knowledge"
    TASK = "Task"