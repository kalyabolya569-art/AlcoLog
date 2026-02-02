"""Record management endpoints."""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from datetime import datetime, timedelta
from app.database import get_db
from app.schemas.record import (
    RecordCreateSchema,
    RecordUpdateSchema,
    RecordResponseSchema,
    RecordsListSchema,
    TodayRecordResponseSchema
)
from app.services.record_service import record_service
from app.api.v1.dependencies import get_current_user
from app.models.user import User
from app.core.exceptions import DuplicateRecordException

router = APIRouter()


@router.post("/")
async def create_record(
    record_data: RecordCreateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Create a new alcohol record.
    One record per day is allowed.
    Returns record and recommended article if user consumed alcohol.
    """
    try:
        record = await record_service.create_record(
            db,
            user_id=current_user.id,
            record_date=record_data.date,
            consumed=record_data.consumed,
            notes=record_data.notes,
            mood=record_data.mood.value if record_data.mood else None,
            energy_level=record_data.energy_level
        )

        # Get recommended article if user consumed alcohol
        recommended_article = None
        if record_data.consumed:
            recommended_article = await record_service.get_recommended_article(
                db,
                current_user.id,
                consumed=True
            )

        return {
            "record": record.to_dict(),
            "recommended_article": recommended_article
        }
    except DuplicateRecordException as e:
        from fastapi import HTTPException, status
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e.detail)
        )


@router.get("/", response_model=RecordsListSchema)
async def get_records(
    start_date: Optional[datetime] = Query(None, description="Start date filter"),
    end_date: Optional[datetime] = Query(None, description="End date filter"),
    limit: int = Query(100, ge=1, le=100),
    offset: int = Query(0, ge=0),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Get user's records with optional date filtering and pagination.
    """
    records, total = await record_service.get_records(
        db,
        user_id=current_user.id,
        start_date=start_date,
        end_date=end_date,
        limit=limit,
        offset=offset
    )

    # Calculate statistics
    sober_days = sum(1 for r in records if not r.consumed)
    drinking_days = len(records) - sober_days

    return RecordsListSchema(
        records=[r.to_dict() for r in records],
        total=total,
        sober_days=sober_days,
        drinking_days=drinking_days,
        current_streak=current_user.current_streak
    )


@router.get("/today", response_model=TodayRecordResponseSchema)
async def get_today_record(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Get today's record.
    Returns whether user has recorded today and the record if exists.
    """
    record = await record_service.get_today_record(db, current_user.id)
    today = datetime.now().strftime("%Y-%m-%d")

    return TodayRecordResponseSchema(
        record=record.to_dict() if record else None,
        is_recorded=record is not None,
        date=today
    )


@router.get("/{record_id}", response_model=RecordResponseSchema)
async def get_record(
    record_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Get specific record by ID.
    """
    record = await record_service.get_record_by_id(db, record_id, current_user.id)
    if not record:
        from fastapi import HTTPException, status
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found"
        )
    return record


@router.put("/{record_id}", response_model=RecordResponseSchema)
async def update_record(
    record_id: str,
    record_data: RecordUpdateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Update existing record.
    """
    # Prepare update data
    update_data = {}
    if record_data.consumed is not None:
        update_data["consumed"] = record_data.consumed
    if record_data.notes is not None:
        update_data["notes"] = record_data.notes
    if record_data.mood is not None:
        update_data["mood"] = record_data.mood.value
    if record_data.energy_level is not None:
        update_data["energy_level"] = record_data.energy_level

    record = await record_service.update_record(
        db,
        record_id,
        current_user.id,
        **update_data
    )
    return record


@router.delete("/{record_id}")
async def delete_record(
    record_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Delete a record.
    """
    await record_service.delete_record(db, record_id, current_user.id)
    return {"message": "Record deleted successfully"}


@router.get("/stats/summary")
async def get_records_summary(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Get records summary statistics.
    """
    # Get this week's records
    today = datetime.now().date()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)

    records_week, _ = await record_service.get_records(
        db,
        user_id=current_user.id,
        start_date=datetime.combine(week_start, datetime.min.time()),
        end_date=datetime.combine(week_end, datetime.max.time()),
        limit=100
    )

    # Get this month's records
    month_start = today.replace(day=1)
    records_month, _ = await record_service.get_records(
        db,
        user_id=current_user.id,
        start_date=datetime.combine(month_start, datetime.min.time()),
        limit=100
    )

    sober_percentage = (
        (current_user.sober_days_count / current_user.total_records * 100)
        if current_user.total_records > 0 else 0.0
    )

    return {
        "total_records": current_user.total_records,
        "sober_days": current_user.sober_days_count,
        "drinking_days": current_user.total_records - current_user.sober_days_count,
        "current_streak": current_user.current_streak,
        "longest_streak": current_user.longest_streak,
        "sober_percentage": round(sober_percentage, 1),
        "this_week_records": len(records_week),
        "this_month_records": len(records_month),
        "this_week_sober_days": sum(1 for r in records_week if not r.consumed),
        "this_month_sober_days": sum(1 for r in records_month if not r.consumed),
    }
