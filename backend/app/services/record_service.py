"""Record service for business logic."""
from typing import Optional, List, Tuple, Dict, Any
from datetime import datetime, timedelta, date
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func, desc
from sqlalchemy.orm import selectinload
from app.models.record import AlcoholRecord
from app.models.user import User
from app.core.exceptions import (
    RecordNotFoundException,
    DuplicateRecordException
)
import uuid


class RecordService:
    """Service for record operations."""

    @staticmethod
    async def create_record(
        db: AsyncSession,
        user_id: str,
        record_date: datetime,
        consumed: bool,
        notes: Optional[str] = None,
        mood: Optional[str] = None,
        energy_level: Optional[int] = None
    ) -> AlcoholRecord:
        """Create a new alcohol record."""
        # Check if record already exists for this date
        existing = await RecordService.get_record_by_date(db, user_id, record_date)
        if existing:
            raise DuplicateRecordException(record_date.strftime("%Y-%m-%d"))

        # Create new record
        record = AlcoholRecord(
            id=str(uuid.uuid4()),
            user_id=user_id,
            date=record_date,
            consumed=consumed,
            notes=notes,
            mood=mood,
            energy_level=energy_level
        )
        db.add(record)
        await db.commit()
        await db.refresh(record)

        # Update user statistics
        await RecordService.update_user_stats(db, user_id)

        return record

    @staticmethod
    async def get_record_by_id(
        db: AsyncSession,
        record_id: str,
        user_id: str
    ) -> Optional[AlcoholRecord]:
        """Get record by ID."""
        result = await db.execute(
            select(AlcoholRecord).where(
                and_(
                    AlcoholRecord.id == record_id,
                    AlcoholRecord.user_id == user_id
                )
            )
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_record_by_date(
        db: AsyncSession,
        user_id: str,
        record_date: datetime
    ) -> Optional[AlcoholRecord]:
        """Get record by date for user."""
        # Normalize to start of day
        start_of_day = record_date.replace(hour=0, minute=0, second=0, microsecond=0)
        end_of_day = start_of_day + timedelta(days=1)

        result = await db.execute(
            select(AlcoholRecord).where(
                and_(
                    AlcoholRecord.user_id == user_id,
                    AlcoholRecord.date >= start_of_day,
                    AlcoholRecord.date < end_of_day
                )
            )
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_records(
        db: AsyncSession,
        user_id: str,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        limit: int = 100,
        offset: int = 0
    ) -> Tuple[List[AlcoholRecord], int]:
        """Get user records with date filtering and pagination."""
        # Build query
        query = select(AlcoholRecord).where(AlcoholRecord.user_id == user_id)

        # Add date filters
        if start_date:
            query = query.where(AlcoholRecord.date >= start_date)
        if end_date:
            query = query.where(AlcoholRecord.date <= end_date)

        # Get total count
        count_query = select(func.count()).select_from(query.alias())
        total_result = await db.execute(count_query)
        total = total_result.scalar() or 0

        # Add ordering and pagination
        query = query.order_by(desc(AlcoholRecord.date)).limit(limit).offset(offset)

        result = await db.execute(query)
        records = result.scalars().all()

        return list(records), total

    @staticmethod
    async def update_record(
        db: AsyncSession,
        record_id: str,
        user_id: str,
        **kwargs
    ) -> AlcoholRecord:
        """Update existing record."""
        record = await RecordService.get_record_by_id(db, record_id, user_id)
        if not record:
            raise RecordNotFoundException(record_id)

        # Update fields
        for key, value in kwargs.items():
            if hasattr(record, key) and value is not None:
                setattr(record, key, value)

        await db.commit()
        await db.refresh(record)

        # Update user statistics
        await RecordService.update_user_stats(db, user_id)

        return record

    @staticmethod
    async def delete_record(
        db: AsyncSession,
        record_id: str,
        user_id: str
    ) -> bool:
        """Delete a record."""
        record = await RecordService.get_record_by_id(db, record_id, user_id)
        if not record:
            raise RecordNotFoundException(record_id)

        await db.delete(record)
        await db.commit()

        # Update user statistics
        await RecordService.update_user_stats(db, user_id)

        return True

    @staticmethod
    async def get_today_record(
        db: AsyncSession,
        user_id: str
    ) -> Optional[AlcoholRecord]:
        """Get today's record for user."""
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        return await RecordService.get_record_by_date(db, user_id, today)

    @staticmethod
    async def calculate_streaks(
        db: AsyncSession,
        user_id: str
    ) -> Tuple[int, int]:
        """
        Calculate current and longest streaks of sober days.
        Returns (current_streak, longest_streak).
        """
        # Get all records ordered by date
        result = await db.execute(
            select(AlcoholRecord)
            .where(AlcoholRecord.user_id == user_id)
            .order_by(AlcoholRecord.date)
        )
        records = result.scalars().all()

        if not records:
            return 0, 0

        current_streak = 0
        longest_streak = 0
        temp_streak = 0
        last_was_sober = False

        for record in records:
            if not record.consumed:
                # Sober day
                if last_was_sober:
                    temp_streak += 1
                else:
                    temp_streak = 1
                    last_was_sober = True

                # Update longest if needed
                if temp_streak > longest_streak:
                    longest_streak = temp_streak
            else:
                # Drinking day - reset streak
                last_was_sober = False
                temp_streak = 0

        # Calculate current streak (from most recent backwards)
        today = datetime.now().date()
        current_streak = 0

        # Get records in reverse order (newest first)
        for record in reversed(records):
            if not record.consumed:
                current_streak += 1
            else:
                # Check if this is today or recent
                if record.date.date() == today:
                    current_streak = 0
                break

        return current_streak, longest_streak

    @staticmethod
    async def update_user_stats(db: AsyncSession, user_id: str):
        """Update user statistics based on records."""
        # Get total counts
        result = await db.execute(
            select(
                func.count().label('total'),
                func.sum(func.cast(~AlcoholRecord.consumed, int)).label('sober')
            ).where(AlcoholRecord.user_id == user_id)
        )
        stats = result.one()

        total_records = stats.total or 0
        sober_days_count = stats.sober or 0

        # Calculate streaks
        current_streak, longest_streak = await RecordService.calculate_streaks(db, user_id)

        # Update user
        from app.services.user_service import user_service
        await user_service.update_user(
            db,
            user_id,
            total_records=total_records,
            sober_days_count=sober_days_count,
            current_streak=current_streak,
            longest_streak=max(longest_streak, longest_streak)
        )

    @staticmethod
    async def get_recommended_article(
        db: AsyncSession,
        user_id: str,
        consumed: bool
    ) -> Optional[Dict[str, Any]]:
        """
        Get recommended article based on user's drinking record.
        If user consumed alcohol today, recommend article about alcohol harm.
        """
        if not consumed:
            # No recommendation if user didn't drink
            return None

        # Import here to avoid circular dependency
        from app.services.article_service import article_service

        # Get featured articles about alcohol harm
        articles, total = await article_service.get_articles(
            db,
            is_featured=True,
            category="health",
            limit=1
        )

        if articles and len(articles) > 0:
            article = articles[0]
            return {
                "id": article.id,
                "title": article.title,
                "summary": article.summary,
                "source": article.source,
                "sourceUrl": article.source_url,
                "category": article.category
            }

        return None


# Global record service instance
record_service = RecordService()
