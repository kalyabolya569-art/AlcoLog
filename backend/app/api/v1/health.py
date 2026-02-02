"""Health check endpoints for AlcoLog API."""
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Dict, Any
from sqlalchemy import text
from app.database import get_db
from app.core.cache import cache_service
from app.core.config import settings
import logging
import time

logger = logging.getLogger(__name__)

router = APIRouter()


class HealthStatus(BaseModel):
    """Health check response model."""
    status: str
    version: str
    environment: str


class DetailedHealthStatus(HealthStatus):
    """Detailed health check response model."""
    services: Dict[str, Any]
    uptime: str


# Store startup time
_startup_time = time.time()


@router.get("/health", response_model=HealthStatus, tags=["health"])
async def health_check():
    """
    Basic health check.
    Doesn't require connections to external services.
    """
    return HealthStatus(
        status="healthy",
        version=settings.app_version,
        environment=settings.environment,
    )


@router.get("/health/ready", response_model=HealthStatus, tags=["health"])
async def readiness_check():
    """
    Readiness probe - check if application is ready to handle requests.
    Used by Kubernetes for pod readiness checks.
    """
    return HealthStatus(
        status="ready",
        version=settings.app_version,
        environment=settings.environment,
    )


@router.get("/health/live", response_model=HealthStatus, tags=["health"])
async def liveness_check():
    """
    Liveness probe - check if application is alive.
    Used by Kubernetes to restart stuck pods.
    """
    return HealthStatus(
        status="alive",
        version=settings.app_version,
        environment=settings.environment,
    )


@router.get("/health/detailed", response_model=DetailedHealthStatus, tags=["health"])
async def detailed_health_check(db=Depends(get_db)):
    """
    Detailed health check of all services.
    Checks database and Redis connections.
    """
    services_status = {}
    all_healthy = True

    # ===== Database Check =====
    try:
        result = await db.execute(text("SELECT 1"))
        await result.fetchone()
        services_status["database"] = {
            "status": "healthy",
            "message": "Database connection successful"
        }
    except Exception as e:
        services_status["database"] = {
            "status": "unhealthy",
            "error": str(e)
        }
        all_healthy = False

    # ===== Redis Check =====
    try:
        await cache_service.set("health_check", "ok", expire=10)
        result = await cache_service.get("health_check")
        if result == "ok":
            services_status["redis"] = {
                "status": "healthy",
                "message": "Redis connection successful"
            }
        else:
            raise Exception("Redis returned unexpected value")
    except Exception as e:
        services_status["redis"] = {
            "status": "unhealthy",
            "error": str(e)
        }
        all_healthy = False

    # ===== Overall Status =====
    overall_status = "healthy" if all_healthy else "unhealthy"

    # ===== Uptime =====
    uptime_seconds = time.time() - _startup_time
    uptime_str = f"{int(uptime_seconds // 60)} minutes"

    return DetailedHealthStatus(
        status=overall_status,
        version=settings.app_version,
        environment=settings.environment,
        services=services_status,
        uptime=uptime_str
    )
