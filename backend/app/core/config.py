"""Configuration management for AlcoLog application."""
from typing import List, Optional
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration with validation."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    # ===== Database =====
    database_url: str = Field(
        default="postgresql+asyncpg://postgres:password@localhost:5432/alcolog",
        description="PostgreSQL connection URL with asyncpg driver"
    )
    database_pool_size: int = Field(default=20, ge=5, le=100)
    database_max_overflow: int = Field(default=30, ge=5, le=100)

    # ===== Redis =====
    redis_url: str = Field(
        default="redis://localhost:6379/0",
        description="Redis connection URL"
    )
    redis_decode_responses: bool = True

    # ===== Security =====
    secret_key: str = Field(
        default="CHANGE_ME_IN_PRODUCTION_USE_OPENSSL_RAND_HEX_32_1234567890abcdef",
        min_length=32,
        description="Secret key for JWT token signing"
    )
    algorithm: str = Field(default="HS256")
    access_token_expire_minutes: int = Field(default=30, ge=5, le=1440)
    refresh_token_expire_days: int = Field(default=7, ge=1, le=30)

    # ===== Application =====
    app_version: str = "1.0.0"
    app_name: str = "AlcoLog API"
    debug: bool = Field(default=False)
    environment: str = Field(
        default="development",
        pattern="^(development|staging|production)$"
    )
    log_level: str = Field(
        default="INFO",
        pattern="^(DEBUG|INFO|WARNING|ERROR|CRITICAL)$"
    )

    # ===== CORS =====
    cors_origins: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:8000"],
        description="Allowed CORS origins"
    )
    cors_allow_credentials: bool = True
    cors_allow_methods: List[str] = ["*"]
    cors_allow_headers: List[str] = ["*"]

    # ===== External Services =====
    firebase_credentials_path: Optional[str] = Field(default=None)
    firebase_project_id: Optional[str] = Field(default=None)
    sentry_dsn: Optional[str] = Field(default=None)

    # ===== Rate Limiting =====
    rate_limit_requests_per_minute: int = Field(default=60, ge=10, le=1000)
    rate_limit_burst: int = Field(default=10, ge=5, le=100)

    # ===== Pagination =====
    default_page_size: int = Field(default=20, ge=1, le=100)
    max_page_size: int = Field(default=100, ge=1, le=1000)

    # ===== Notifications =====
    daily_reminder_time: str = Field(default="09:00")
    weekly_report_day: int = Field(
        default=0,
        ge=0,
        le=6,
        description="0=Monday, 6=Sunday"
    )
    weekly_report_time: str = Field(default="10:00")

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, v):
        """Parse CORS origins from comma-separated string or list."""
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v

    @field_validator("secret_key")
    @classmethod
    def validate_secret_key(cls, v, info):
        """Validate SECRET_KEY is changed in production."""
        if info.data.get("environment") == "production" and "CHANGE_ME" in v:
            raise ValueError("SECRET_KEY must be changed in production!")
        if len(v) < 32:
            raise ValueError("SECRET_KEY must be at least 32 characters long")
        return v


# Global settings instance
settings = Settings()
