"""User service for business logic."""
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.models.user import User
from app.core.security import (
    generate_random_id,
    get_password_hash,
    verify_password
)
from app.core.exceptions import (
    UserNotFoundException,
    UserAlreadyExistsException,
    InvalidCredentialsException
)
import uuid


class UserService:
    """Service for user operations."""

    @staticmethod
    async def create_anonymous_user(db: AsyncSession) -> User:
        """Create a new anonymous user."""
        user = User(
            id=str(uuid.uuid4()),
            anonymous_id=generate_random_id(),
            is_anonymous=True,
            is_active=True,
            preferences={
                "timezone": "UTC",
                "notification_time": "09:00",
                "language": "ru",
                "daily_reminder_enabled": True,
                "weekly_report_enabled": True
            }
        )
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user

    @staticmethod
    async def create_registered_user(
        db: AsyncSession,
        email: str,
        password: str
    ) -> User:
        """Create a new registered user."""
        # Check if user with email already exists
        result = await db.execute(
            select(User).where(User.email == email)
        )
        existing_user = result.scalar_one_or_none()

        if existing_user:
            raise UserAlreadyExistsException(email=email)

        # Create new user
        user = User(
            id=str(uuid.uuid4()),
            anonymous_id=generate_random_id(),
            email=email,
            hashed_password=get_password_hash(password),
            is_anonymous=False,
            is_active=True,
            preferences={
                "timezone": "UTC",
                "notification_time": "09:00",
                "language": "ru",
                "daily_reminder_enabled": True,
                "weekly_report_enabled": True
            }
        )
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user

    @staticmethod
    async def get_user_by_id(
        db: AsyncSession,
        user_id: str
    ) -> Optional[User]:
        """Get user by ID."""
        result = await db.execute(
            select(User).where(User.id == user_id)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_user_by_email(
        db: AsyncSession,
        email: str
    ) -> Optional[User]:
        """Get user by email."""
        result = await db.execute(
            select(User).where(User.email == email)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_user_by_anonymous_id(
        db: AsyncSession,
        anonymous_id: str
    ) -> Optional[User]:
        """Get user by anonymous ID."""
        result = await db.execute(
            select(User).where(User.anonymous_id == anonymous_id)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def authenticate_user(
        db: AsyncSession,
        email: Optional[str] = None,
        password: Optional[str] = None,
        anonymous_id: Optional[str] = None
    ) -> User:
        """
        Authenticate user.
        Supports both email/password and anonymous authentication.
        """
        if anonymous_id:
            # Anonymous login
            user = await UserService.get_user_by_anonymous_id(db, anonymous_id)
            if not user:
                raise UserNotFoundException()
            return user

        if email and password:
            # Email/password login
            user = await UserService.get_user_by_email(db, email)
            if not user:
                raise InvalidCredentialsException()

            if not verify_password(password, user.hashed_password):
                raise InvalidCredentialsException()

            return user

        raise InvalidCredentialsException()

    @staticmethod
    async def update_user(
        db: AsyncSession,
        user_id: str,
        **kwargs
    ) -> User:
        """Update user data."""
        user = await UserService.get_user_by_id(db, user_id)
        if not user:
            raise UserNotFoundException(user_id)

        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)

        await db.commit()
        await db.refresh(user)
        return user

    @staticmethod
    async def update_fcm_token(
        db: AsyncSession,
        user_id: str,
        fcm_token: Optional[str]
    ) -> User:
        """Update user's FCM token."""
        return await UserService.update_user(
            db,
            user_id,
            fcm_token=fcm_token
        )


# Global user service instance
user_service = UserService()
