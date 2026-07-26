from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str

    DATABASE_URL: str

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    PREFERRED_AI_PROVIDER: str = "gemini"

    GEMINI_API_KEY: str | None = None
    OPENAI_API_KEY: str | None = None
    ANTHROPIC_API_KEY: str | None = None

    GEMINI_MODEL: str = "gemini-flash-latest"
    OPENAI_MODEL: str = "gpt-5"
    ANTHROPIC_MODEL: str = "claude-sonnet-4"

    AI_TIMEOUT: int = 60
    AI_RETRY_COUNT: int = 3

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()