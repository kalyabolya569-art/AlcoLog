"""Common dependencies for API endpoints."""
from typing import Optional
from fastapi import Depends, Header, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.services.user_service import user_service
from app.models.user import User
from app.core.security import verify_token
from app.core.exceptions import InvalidTokenException, TokenExpiredException

security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
) -> User:
    """
    Get current authenticated user from JWT token.
    Used as dependency in protected endpoints.
    """
    token = credentials.credentials

    # Verify token and get user_id
    user_id = verify_token(token, token_type="access")
    if user_id is None:
        raise InvalidTokenException("Invalid or expired token")

    # Get user from database
    user = await user_service.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User is inactive"
        )

    return user


async def get_current_user_optional(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(
        HTTPBearer(auto_error=False)
    ),
    db: AsyncSession = Depends(get_db)
) -> Optional[User]:
    """
    Get current user if authenticated, otherwise return None.
    Used for optional authentication.
    """
    if credentials is None:
        return None

    try:
        return await get_current_user(credentials, db)
    except HTTPException:
        return None


async def get_anonymous_user(
    anonymous_id: str = Header(..., alias="X-Anonymous-ID"),
    db: AsyncSession = Depends(get_db)
) -> User:
    """
    Get or create anonymous user by anonymous_id.
    Used for anonymous authentication.
    """
    user = await user_service.get_user_by_anonymous_id(db, anonymous_id)

    if not user:
        # Create new anonymous user
        user = await user_service.create_anonymous_user(db)

    return user
