"""Authentication schemas."""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class LoginSchema(BaseModel):
    """Schema for login."""
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    anonymous_id: Optional[str] = None


class RegisterSchema(BaseModel):
    """Schema for registration."""
    email: EmailStr
    password: str = Field(..., min_length=8)


class TokenResponseSchema(BaseModel):
    """Schema for token response."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class RefreshTokenSchema(BaseModel):
    """Schema for refresh token request."""
    refresh_token: str


class AuthResponseSchema(BaseModel):
    """Schema for authentication response."""
    user: dict
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
