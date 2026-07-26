from enum import Enum


class GoalCategory(str, Enum):
    CAREER = "Career"
    ACADEMIC = "Academic"
    HEALTH = "Health"
    FINANCE = "Finance"
    PERSONAL = "Personal"
    BUSINESS = "Business"
    PROJECT = "Project"
    SKILL = "Skill"


class GoalStatus(str, Enum):
    ACTIVE = "Active"
    COMPLETED = "Completed"
    PAUSED = "Paused"
    CANCELLED = "Cancelled"


class GoalPriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class DocumentStatus(str, Enum):
    PROCESSING = "processing"
    READY = "ready"
    FAILED = "failed"