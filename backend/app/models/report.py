"""Weekly report model for summarizing alcohol consumption."""
from sqlalchemy import Column, String, DateTime, Boolean, Integer, Float, Index, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.models.base import BaseModel
from typing import Dict, Any


class WeeklyReport(BaseModel):
    """
    Model for weekly reports.
    Stores summary of alcohol consumption for a week.
    """
    __tablename__ = "weekly_reports"

    # Foreign key
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    # Report period
    week_start = Column(DateTime(timezone=True), nullable=False, index=True)
    week_end = Column(DateTime(timezone=True), nullable=False)
    week_number = Column(Integer, nullable=False)  # Week number in year
    year = Column(Integer, nullable=False)  # Year

    # Statistics for the week
    total_days = Column(Integer, nullable=False)  # Total days in week (usually 7)
    recorded_days = Column(Integer, nullable=False, default=0)  # Days with entries
    sober_days = Column(Integer, nullable=False, default=0)  # Days without alcohol
    drinking_days = Column(Integer, nullable=False, default=0)  # Days with consumption

    # Personalized message
    message_title = Column(String(500), nullable=True)
    message_body = Column(Text, nullable=True)

    # Recommended article
    recommended_article_id = Column(String(36), nullable=True)

    # Send status
    sent = Column(Boolean, default=False, nullable=False, index=True)
    sent_at = Column(DateTime(timezone=True), nullable=True)
    viewed = Column(Boolean, default=False, nullable=False)
    viewed_at = Column(DateTime(timezone=True), nullable=True)

    # Indexes
    __table_args__ = (
        Index('idx_report_user_week', 'user_id', 'week_start'),
        Index('idx_report_year_week', 'year', 'week_number'),
        Index('idx_report_sent_week', 'sent', 'week_start'),
        Index('idx_report_user_year_week', 'user_id', 'year', 'week_number', unique=True),
    )

    # Relationship
    user = relationship("User", back_populates="weekly_reports")

    def __repr__(self):
        return f"<WeeklyReport(id={self.id}, user_id={self.user_id}, week_start={self.week_start})>"

    @property
    def percentage(self) -> float:
        """Percentage of sober days."""
        if self.total_days == 0:
            return 0.0
        return round((self.sober_days / self.total_days) * 100, 1)

    @property
    def completion_rate(self) -> float:
        """Completion rate (how many days of the week are recorded)."""
        if self.total_days == 0:
            return 0.0
        return round((self.recorded_days / self.total_days) * 100, 1)

    def to_dict(self) -> Dict[str, Any]:
        """Convert report to dictionary for API responses."""
        return {
            "id": self.id,
            "userId": self.user_id,
            "weekStart": self.week_start.isoformat() if self.week_start else None,
            "weekEnd": self.week_end.isoformat() if self.week_end else None,
            "weekNumber": self.week_number,
            "year": self.year,
            "totalDays": self.total_days,
            "recordedDays": self.recorded_days,
            "soberDays": self.sober_days,
            "drinkingDays": self.drinking_days,
            "percentage": self.percentage,
            "completionRate": self.completion_rate,
            "messageTitle": self.message_title,
            "messageBody": self.message_body,
            "recommendedArticleId": self.recommended_article_id,
            "sent": self.sent,
            "sentAt": self.sent_at.isoformat() if self.sent_at else None,
            "viewed": self.viewed,
            "viewedAt": self.viewed_at.isoformat() if self.viewed_at else None,
            "createdAt": self.created_at.isoformat() if self.created_at else None,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }
