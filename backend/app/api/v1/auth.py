"""Authentication endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.auth import (
    LoginSchema,
    RegisterSchema,
    TokenResponseSchema,
    AuthResponseSchema
)
from app.schemas.user import UserResponseSchema
from app.services.user_service import user_service
from app.core.security import (
    create_access_token,
    create_refresh_token
)
from app.core.exceptions import InvalidCredentialsException
from app.api.v1.dependencies import get_current_user

router = APIRouter()


@router.post("/register", response_model=AuthResponseSchema)
async def register(
    user_data: RegisterSchema,
    db: AsyncSession = Depends(get_db)
):
    """
    Register a new user with email and password.
    """
    # Create user
    user = await user_service.create_registered_user(
        db,
        email=user_data.email,
        password=user_data.password
    )

    # Create tokens
    access_token = create_access_token(data={"sub": user.id})
    refresh_token = create_refresh_token(data={"sub": user.id})

    return {
        "user": user.to_dict(),
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post("/login", response_model=AuthResponseSchema)
async def login(
    credentials: LoginSchema,
    db: AsyncSession = Depends(get_db)
):
    """
    Login user.
    Supports both email/password and anonymous login.
    """
    # Authenticate user
    try:
        user = await user_service.authenticate_user(
            db,
            email=credentials.email,
            password=credentials.password,
            anonymous_id=credentials.anonymous_id
        )
    except InvalidCredentialsException:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create tokens
    access_token = create_access_token(data={"sub": user.id})
    refresh_token = create_refresh_token(data={"sub": user.id})

    return {
        "user": user.to_dict(),
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post("/refresh", response_model=TokenResponseSchema)
async def refresh_token(
    refresh_token: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Refresh access token using refresh token.
    """
    from app.core.security import verify_token

    # Verify refresh token
    user_id = verify_token(refresh_token, token_type="refresh")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )

    # Check user exists and is active
    user = await user_service.get_user_by_id(db, user_id)
    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found or inactive"
        )

    # Create new access token
    access_token = create_access_token(data={"sub": user.id})

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "expires_in": 30 * 60  # 30 minutes
    }


@router.post("/logout")
async def logout(
    current_user = Depends(get_current_user)
):
    """
    Logout user.
    In a real application, you would add the token to a blacklist.
    For now, client should just discard the token.
    """
    # TODO: Implement token blacklist using Redis
    return {"message": "Successfully logged out"}


@router.get("/me", response_model=UserResponseSchema)
async def get_current_user_info(
    current_user = Depends(get_current_user)
):
    """
    Get current authenticated user info.
    """
    return current_user
