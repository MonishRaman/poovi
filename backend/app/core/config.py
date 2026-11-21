from pathlib import Path

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str
    APP_VERSION: str

    DATABASE_URL: str

    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    PREFERRED_AI_PROVIDER: str = "gemini"

    GEMINI_API_KEY: str | None = None
    OPENAI_API_KEY: str | None = None
    ANTHROPIC_API_KEY: str | None = None

    GEMINI_MODEL: str = "gemini-flash-latest"
    GEMINI_EMBEDDING_MODEL: str = "gemini-embedding-2"
    OPENAI_MODEL: str = "gpt-5"
    ANTHROPIC_MODEL: str = "claude-sonnet-4"

    KNOWLEDGE_SIMILARITY_THRESHOLD: float = 0.50
    KNOWLEDGE_MAX_CHUNKS: int = 5

    AI_TIMEOUT: int = 60
    AI_RETRY_COUNT: int = 5

    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent

    DOCUMENT_STORAGE: Path = (
        Path(__file__).resolve().parent.parent.parent
        / "storage"
        / "documents"
    )

    MAX_DOCUMENT_SIZE: int = 25 * 1024 * 1024
    USER_STORAGE_QUOTA_BYTES: int = 100 * 1024 * 1024

    SUPPORTED_DOCUMENT_TYPES: set[str] = {
        ".pdf", ".docx", ".pptx", ".txt", ".md"
    }

    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ]

    RATE_LIMIT_ENABLED: bool = True

    @field_validator("SECRET_KEY")
    @classmethod
    def validate_secret_key(cls, value: str) -> str:
        if len(value) < 32:
            raise ValueError("SECRET_KEY must contain at least 32 characters")
        return value

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parent.parent.parent / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
