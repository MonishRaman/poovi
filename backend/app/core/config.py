from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # --------------------------------------------------
    # Application
    # --------------------------------------------------
    APP_NAME: str
    APP_VERSION: str

    # --------------------------------------------------
    # Database
    # --------------------------------------------------
    DATABASE_URL: str

    # --------------------------------------------------
    # Authentication
    # --------------------------------------------------
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # --------------------------------------------------
    # AI Providers
    # --------------------------------------------------
    PREFERRED_AI_PROVIDER: str = "gemini"

    GEMINI_API_KEY: str | None = None
    OPENAI_API_KEY: str | None = None
    ANTHROPIC_API_KEY: str | None = None

    # --------------------------------------------------
    # AI Models
    # --------------------------------------------------
    GEMINI_MODEL: str = "gemini-2.5-flash"
    GEMINI_MODEL: str = "gemini-flash-latest"
    GEMINI_EMBEDDING_MODEL: str = "gemini-embedding-2"

    OPENAI_MODEL: str = "gpt-5"

    ANTHROPIC_MODEL: str = "claude-sonnet-4"

    # --------------------------------------------------
    # AI Configuration
    # --------------------------------------------------
    AI_TIMEOUT: int = 60
    AI_RETRY_COUNT: int = 3

    # --------------------------------------------------
    # Document Storage
    # --------------------------------------------------
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent

    DOCUMENT_STORAGE: Path = (
        Path(__file__).resolve().parent.parent.parent
        / "storage"
        / "documents"
    )

    MAX_DOCUMENT_SIZE: int = 25 * 1024 * 1024

    SUPPORTED_DOCUMENT_TYPES: set[str] = {
        ".pdf",
        ".docx",
        ".pptx",
        ".txt",
        ".md",
    }

    # --------------------------------------------------
    # Configuration
    # --------------------------------------------------
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()