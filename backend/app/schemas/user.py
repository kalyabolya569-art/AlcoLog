"""User schemas for validation and serialization."""
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional, Dict, Any
from datetime import datetime


class UserPreferencesSchema(BaseModel):
    """User preferences schema."""
    timezone: str = "UTC"
    notification_time: str = "09:00"
    language: str = "ru"
    daily_reminder_enabled: bool = True
    weekly_report_enabled: bool = True

    @field_validator("notification_time")
    @classmethod
    def validate_time_format(cls, v: str) -> str:
        """Validate time format HH:MM."""
        try:
            hours, minutes = v.split(":")
            if not (0 <= int(hours) <= 23 and 0 <= int(minutes) <= 59):
                raise ValueError("Invalid time format")
        except ValueError:
            raise ValueError("Time must be in HH:MM format")
        return v


class UserBaseSchema(BaseModel):
    """Base user schema."""
    email: Optional[EmailStr] = None
    preferences: UserPreferencesSchema = Field(default_factory=UserPreferencesSchema)


class UserCreateSchema(BaseModel):
    """Schema for creating user (anonymous or registered)."""
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(None, min_length=8)
    anonymous_id: Optional[str] = None

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: Optional[str], info) -> Optional[str]:
        """Validate password if provided."""
        if v is not None:
            if not any(c.isdigit() for c in v):
                raise ValueError("Password must contain at least one digit")
            if not any(c.isupper() for c in v):
                raise ValueError("Password must contain at least one uppercase letter")
        return v


class UserUpdateSchema(BaseModel):
    """Schema for updating user."""
    email: Optional[EmailStr] = None
    preferences: Optional[UserPreferencesSchema] = None
    fcm_token: Optional[str] = None


class UserResponseSchema(BaseModel):
    """Schema for user response."""
    id: str
    anonymous_id: str
    email: Optional[str] = None
    is_anonymous: bool
    is_active: bool
    preferences: Dict[str, Any]
    total_records: int
    sober_days_count: int
    current_streak: int
    longest_streak: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class UserStatsSchema(BaseModel):
    """Schema for user statistics."""
    total_records: int
    sober_days_count: int
    drinking_days_count: int
    current_streak: int
    longest_streak: int
    sober_percentage: float
    this_week_records: int
    this_month_records: int
