"""Custom exceptions for AlcoLog application."""
from fastapi import HTTPException, status
from typing import Optional, Dict, Any


class AlcoLogException(HTTPException):
    """Base exception for all AlcoLog exceptions."""

    def __init__(
        self,
        status_code: int,
        detail: str,
        headers: Optional[Dict[str, Any]] = None,
        error_code: Optional[str] = None,
    ):
        super().__init__(status_code=status_code, detail=detail, headers=headers)
        self.error_code = error_code


# ===== Authentication Exceptions =====

class AuthenticationException(AlcoLogException):
    """Base exception for authentication errors."""

    def __init__(self, detail: str = "Could not validate credentials"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
            error_code="AUTHENTICATION_FAILED"
        )


class InvalidCredentialsException(AuthenticationException):
    """Invalid credentials."""

    def __init__(self):
        super().__init__(detail="Invalid email or password")


class TokenExpiredException(AuthenticationException):
    """Token expired."""

    def __init__(self):
        super().__init__(detail="Token has expired")


class InvalidTokenException(AuthenticationException):
    """Invalid token."""

    def __init__(self, detail: str = "Invalid token"):
        super().__init__(detail=detail)


# ===== User Exceptions =====

class UserNotFoundException(AlcoLogException):
    """User not found."""

    def __init__(self, user_id: Optional[str] = None):
        detail = f"User with id {user_id} not found" if user_id else "User not found"
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=detail,
            error_code="USER_NOT_FOUND"
        )


class UserAlreadyExistsException(AlcoLogException):
    """User already exists."""

    def __init__(self, email: Optional[str] = None):
        detail = f"User with email {email} already exists" if email else "User already exists"
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=detail,
            error_code="USER_ALREADY_EXISTS"
        )


# ===== Record Exceptions =====

class RecordNotFoundException(AlcoLogException):
    """Record not found."""

    def __init__(self, record_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Record with id {record_id} not found",
            error_code="RECORD_NOT_FOUND"
        )


class DuplicateRecordException(AlcoLogException):
    """Duplicate record for date."""

    def __init__(self, date: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Record for date {date} already exists",
            error_code="DUPLICATE_RECORD"
        )


# ===== Article Exceptions =====

class ArticleNotFoundException(AlcoLogException):
    """Article not found."""

    def __init__(self, article_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Article with id {article_id} not found",
            error_code="ARTICLE_NOT_FOUND"
        )


# ===== Validation Exceptions =====

class ValidationException(AlcoLogException):
    """Validation error."""

    def __init__(self, detail: str, field: Optional[str] = None):
        if field:
            detail = f"{field}: {detail}"
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=detail,
            error_code="VALIDATION_ERROR"
        )
