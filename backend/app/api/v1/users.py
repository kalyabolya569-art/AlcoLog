"""User management endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from app.database import get_db
from app.schemas.user import UserUpdateSchema, UserResponseSchema, UserStatsSchema
from app.services.user_service import user_service
from app.api.v1.dependencies import get_current_user
from app.models.user import User
from app.core.exceptions import UserNotFoundException

router = APIRouter()


@router.get("/me", response_model=UserResponseSchema)
async def get_user(
    current_user: User = Depends(get_current_user)
):
    """
    Get current user profile.
    """
    return current_user


@router.put("/me", response_model=UserResponseSchema)
async def update_user(
    user_data: UserUpdateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Update current user profile.
    """
    # Prepare update data
    update_data = {}
    if user_data.email is not None:
        update_data["email"] = user_data.email
    if user_data.preferences is not None:
        update_data["preferences"] = user_data.preferences.model_dump()
    if user_data.fcm_token is not None:
        update_data["fcm_token"] = user_data.fcm_token

    # Update user
    updated_user = await user_service.update_user(
        db,
        current_user.id,
        **update_data
    )

    return updated_user


@router.get("/me/stats", response_model=UserStatsSchema)
async def get_user_stats(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Get current user statistics.
    """
    # Calculate statistics
    total_records = current_user.total_records
    sober_days = current_user.sober_days_count
    drinking_days = total_records - sober_days
    current_streak = current_user.current_streak
    longest_streak = current_user.longest_streak

    # Calculate percentage
    sober_percentage = (
        (sober_days / total_records * 100) if total_records > 0 else 0.0
    )

    # TODO: Calculate this_week_records and this_month_records
    # This would require querying the AlcoholRecord table

    return UserStatsSchema(
        total_records=total_records,
        sober_days_count=sober_days,
        drinking_days_count=drinking_days,
        current_streak=current_streak,
        longest_streak=longest_streak,
        sober_percentage=round(sober_percentage, 1),
        this_week_records=0,  # TODO: implement
        this_month_records=0  # TODO: implement
    )


@router.post("/me/fcm-token")
async def update_fcm_token(
    fcm_token: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Update user's FCM token for push notifications.
    """
    await user_service.update_fcm_token(db, current_user.id, fcm_token)
    return {"message": "FCM token updated successfully"}
