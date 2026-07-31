from dataclasses import dataclass, field


@dataclass
class ProfileContext:

    name: str | None = None

    username: str | None = None

    email: str | None = None

    institution: str | None = None

    department: str | None = None

    semester: str | None = None

    skills: list[str] = field(default_factory=list)

    career_goal: str | None = None

    preferred_language: str | None = None

    timezone: str | None = None
