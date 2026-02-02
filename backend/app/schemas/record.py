"""Record schemas for validation and serialization."""
from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from datetime import datetime
from enum import Enum


class MoodEnum(str, Enum):
    """Mood options."""
    EXCELLENT = "excellent"
    GOOD = "good"
    NORMAL = "normal"
    BAD = "bad"
    TERRIBLE = "terrible"


class RecordBaseSchema(BaseModel):
    """Base record schema."""
    date: datetime = Field(..., description="Record date and time")
    consumed: bool = Field(..., description="Whether alcohol was consumed")
    notes: Optional[str] = Field(None, max_length=1000, description="Optional notes")
    mood: Optional[MoodEnum] = Field(None, description="User's mood")
    energy_level: Optional[int] = Field(None, ge=1, le=10, description="Energy level 1-10")

    @field_validator("date")
    @classmethod
    def validate_date_not_in_future(cls, v: datetime) -> datetime:
        """Ensure date is not in the future."""
        if v > datetime.now():
            raise ValueError("Date cannot be in the future")
        return v


class RecordCreateSchema(RecordBaseSchema):
    """Schema for creating a record."""
    pass


class RecordUpdateSchema(BaseModel):
    """Schema for updating a record."""
    consumed: Optional[bool] = None
    notes: Optional[str] = Field(None, max_length=1000)
    mood: Optional[MoodEnum] = None
    energy_level: Optional[int] = Field(None, ge=1, le=10)


class RecordResponseSchema(BaseModel):
    """Schema for record response."""
    id: str
    user_id: str
    date: datetime
    consumed: bool
    notes: Optional[str] = None
    mood: Optional[str] = None
    energy_level: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class RecordsListSchema(BaseModel):
    """Schema for list of records with statistics."""
    records: List[RecordResponseSchema]
    total: int
    sober_days: int
    drinking_days: int
    current_streak: int


class RecordStatsSchema(BaseModel):
    """Schema for record statistics."""
    total_records: int
    sober_days: int
    drinking_days: int
    current_streak: int
    longest_streak: int
    sober_percentage: float
    this_week_records: int
    this_month_records: int


class TodayRecordResponseSchema(BaseModel):
    """Schema for today's record response."""
    record: Optional[RecordResponseSchema] = None
    is_recorded: bool = False
    date: str
