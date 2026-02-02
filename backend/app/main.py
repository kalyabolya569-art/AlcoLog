"""Main FastAPI application for AlcoLog."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
import logging

from app.core.config import settings
from app.core.logging import setup_logging
from app.api.v1 import health, auth, users, records, articles
from app.core.exceptions import AlcoLogException

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)


def create_application() -> FastAPI:
    """Factory function to create FastAPI application."""

    app = FastAPI(
        title=settings.app_name,
        description="Backend API for AlcoLog - alcohol consumption tracking",
        version=settings.app_version,
        docs_url="/docs" if settings.debug else None,
        redoc_url="/redoc" if settings.debug else None,
        openapi_url="/openapi.json" if settings.debug else None,
    )

    # ===== Middleware =====

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=settings.cors_allow_credentials,
        allow_methods=settings.cors_allow_methods,
        allow_headers=settings.cors_allow_headers,
    )

    # GZip Compression
    app.add_middleware(
        GZipMiddleware,
        minimum_size=1000,
        compresslevel=5,
    )

    # ===== Router =====

    # Health check endpoints (public)
    app.include_router(health.router, tags=["health"])

    # Authentication endpoints (public)
    app.include_router(
        auth.router,
        prefix="/api/v1/auth",
        tags=["authentication"]
    )

    # User endpoints (protected)
    app.include_router(
        users.router,
        prefix="/api/v1/users",
        tags=["users"]
    )

    # Record endpoints (protected)
    app.include_router(
        records.router,
        prefix="/api/v1/records",
        tags=["records"]
    )

    # Article endpoints (public for reading, protected for writing)
    app.include_router(
        articles.router,
        prefix="/api/v1/articles",
        tags=["articles"]
    )

    # TODO: Add more routers here
    # app.include_router(reports.router, prefix="/api/v1/reports", tags=["reports"])

    # ===== Exception Handlers =====

    @app.exception_handler(AlcoLogException)
    async def alcolog_exception_handler(request: Request, exc: AlcoLogException):
        """Handle custom AlcoLog exceptions."""
        logger.error(f"AlcoLogException: {exc.detail}", exc_info=True)
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail, "type": "AlcoLogException"}
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        """Handle HTTP exceptions."""
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        """Handle Pydantic validation errors."""
        logger.warning(f"Validation error: {exc.errors()}")
        return JSONResponse(
            status_code=422,
            content={"detail": "Validation error", "errors": exc.errors()}
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        """Handle unhandled exceptions."""
        logger.error(f"Unhandled exception: {exc}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"}
        )

    # ===== Startup & Shutdown Events =====

    @app.on_event("startup")
    async def startup_event():
        """Actions on application startup."""
        logger.info(f"Starting {settings.app_name} v{settings.app_version}")
        logger.info(f"Environment: {settings.environment}")

        # Initialize database
        from app.database import init_db
        await init_db()

        # Initialize Redis (optional - log warning if not available)
        try:
            from app.core.cache import cache_service
            await cache_service.initialize()
            logger.info("Redis cache initialized")
        except Exception as e:
            logger.warning(f"Redis not available: {e}. Continuing without cache.")

        logger.info("Application started successfully")

    @app.on_event("shutdown")
    async def shutdown_event():
        """Actions on application shutdown."""
        logger.info("Shutting down application...")

        # Close database connections
        from app.database import close_db
        await close_db()

        # Close Redis connection
        from app.core.cache import cache_service
        await cache_service.close()

        logger.info("Application stopped")

    return app


# Create application instance
app = create_application()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
        log_level=settings.log_level.lower(),
    )
