"""Alcohol record model for tracking daily consumption."""
from sqlalchemy import Column, String, Boolean, DateTime, Text, Integer, Index, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import BaseModel
from typing import Dict, Any


class AlcoholRecord(BaseModel):
    """
    Model for tracking daily alcohol consumption.
    Stores user's daily entries.
    """
    __tablename__ = "alcohol_records"

    # Foreign key
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    # Record data
    date = Column(DateTime(timezone=True), nullable=False, index=True)
    consumed = Column(Boolean, nullable=False, default=False, index=True)
    notes = Column(Text, nullable=True)

    # Additional information
    mood = Column(String(50), nullable=True)  # Excellent, Good, Normal, Bad, Terrible
    energy_level = Column(Integer, nullable=True)  # 1-10 scale

    # Composite indexes for query optimization
    __table_args__ = (
        Index('idx_record_user_date', 'user_id', 'date', unique=True),
        Index('idx_record_user_consumed', 'user_id', 'consumed'),
        Index('idx_record_date_consumed', 'date', 'consumed'),
    )

    # Relationship
    user = relationship("User", back_populates="records")

    def __repr__(self):
        return f"<AlcoholRecord(id={self.id}, user_id={self.user_id}, date={self.date}, consumed={self.consumed})>"

    def to_dict(self) -> Dict[str, Any]:
        """Convert record to dictionary for API responses."""
        return {
            "id": self.id,
            "userId": self.user_id,
            "date": self.date.isoformat() if self.date else None,
            "consumed": self.consumed,
            "notes": self.notes,
            "mood": self.mood,
            "energyLevel": self.energy_level,
            "createdAt": self.created_at.isoformat() if self.created_at else None,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }
