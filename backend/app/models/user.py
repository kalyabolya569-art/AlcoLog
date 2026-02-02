"""User model for AlcoLog application."""
from sqlalchemy import Column, String, Boolean, Integer, JSON, Index, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.models.base import BaseModel
from typing import Optional, Dict, Any


class User(BaseModel):
    """
    User model for AlcoLog.
    Supports both anonymous and registered users.
    """
    __tablename__ = "users"

    # Identifiers
    anonymous_id = Column(String(36), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=True)
    hashed_password = Column(String(255), nullable=True)

    # Status
    is_anonymous = Column(Boolean, default=True, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    # FCM token for push notifications
    fcm_token = Column(String(500), index=True, nullable=True)
    fcm_token_updated_at = Column(DateTime(timezone=True), nullable=True)

    # User preferences
    preferences = Column(JSON, default=dict, nullable=False)

    # Statistics (denormalized for performance)
    total_records = Column(Integer, default=0, nullable=False)
    sober_days_count = Column(Integer, default=0, nullable=False)
    current_streak = Column(Integer, default=0, nullable=False)
    longest_streak = Column(Integer, default=0, nullable=False)

    # Indexes
    __table_args__ = (
        Index('idx_user_anonymous_email', 'anonymous_id', 'email'),
        Index('idx_user_active_anonymous', 'is_active', 'is_anonymous'),
    )

    # Relationships
    records = relationship("AlcoholRecord", back_populates="user", cascade="all, delete-orphan")
    weekly_reports = relationship("WeeklyReport", back_populates="user", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User(id={self.id}, anonymous_id={self.anonymous_id}, email={self.email})>"

    def to_dict(self) -> Dict[str, Any]:
        """Convert user to dictionary for API responses."""
        return {
            "id": self.id,
            "anonymousId": self.anonymous_id,
            "email": self.email,
            "isAnonymous": self.is_anonymous,
            "isActive": self.is_active,
            "preferences": self.preferences or {},
            "totalRecords": self.total_records,
            "soberDaysCount": self.sober_days_count,
            "currentStreak": self.current_streak,
            "longestStreak": self.longest_streak,
            "createdAt": self.created_at.isoformat() if self.created_at else None,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }

    def update_fcm_token(self, token: Optional[str]) -> bool:
        """
        Update user's FCM token.
        Returns True if token changed.
        """
        if self.fcm_token != token:
            self.fcm_token = token
            from datetime import datetime, timezone
            self.fcm_token_updated_at = datetime.now(timezone.utc)
            return True
        return False
