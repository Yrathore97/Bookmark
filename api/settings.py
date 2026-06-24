from pydantic_settings import BaseSettings
from pydantic import field_validator
from typing import Optional


class Settings(BaseSettings):
    # ------------------------------------------------------------------ #
    # Database
    # Leave DATABASE_URL blank (or omit it) to use a local SQLite file.
    # SQLite needs zero install — perfect for local development.
    #
    # To use CockroachDB or PostgreSQL instead, set:
    #   DATABASE_URL=cockroachdb://user:pass@host:port/dbname?sslmode=verify-full
    #   DATABASE_URL=postgresql://user:pass@localhost:5432/bookmarkdb
    # ------------------------------------------------------------------ #
    database_url: str = "sqlite:///./bookmarks.db"

    @field_validator("database_url", mode="before")
    @classmethod
    def set_database_url_default(cls, v: str) -> str:
        """Fall back to local SQLite if DATABASE_URL is blank or not set."""
        if not v or not v.strip():
            return "sqlite:///./bookmarks.db"
        return v

    # ------------------------------------------------------------------ #
    # Wikipedia  (public API — no key needed)
    # ------------------------------------------------------------------ #
    wikipedia_api_url: str = "https://en.wikipedia.org/w/api.php"

    # ------------------------------------------------------------------ #
    # Google Gemini  —  get a free key at https://aistudio.google.com/
    # ------------------------------------------------------------------ #
    llm_api_key: str
    llm_model: str = "gemini-1.5-flash"

    # ------------------------------------------------------------------ #
    # JWT Authentication
    # SECRET_KEY can be any long random string — keep it private.
    # ------------------------------------------------------------------ #
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
