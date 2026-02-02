# План разработки Backend для AlcoLog Application

**Версия документа:** 1.0  
**Дата создания:** 2025-01-31  
**Разработчик:** Senior Python Developer  
**Стек технологий:** Python 3.11+ | FastAPI | PostgreSQL 15+ | Uvicorn | Redis | Docker

---

## 📋 Содержание

1. [Обзор проекта](#1-обзор-проекта)
2. [Архитектура и технический стек](#2-архитектура-и-технический-стек)
3. [Этап 0: Подготовка и настройка окружения](#этап-0-подготовка-и-настройка-окружения)
4. [Этап 1: Фундамент проекта (Неделя 1)](#этап-1-фундамент-проекта-неделя-1)
5. [Этап 2: База данных и модели (Неделя 2)](#этап-2-база-данных-и-модели-неделя-2)
6. [Этап 3: Аутентификация и авторизация (Неделя 3)](#этап-3-аутентификация-и-авторизация-неделя-3)
7. [Этап 4: Core API функциональность (Неделя 4)](#этап-4-core-api-функциональность-неделя-4)
8. [Этап 5: Push-уведомления и фоновые задачи (Неделя 5)](#этап-5-push-уведомления-и-фоновые-задачи-неделя-5)
9. [Этап 6: Аналитика и отчёты (Неделя 6)](#этап-6-аналитика-и-отчёты-неделя-6)
10. [Этап 7: Тестирование и оптимизация (Неделя 7)](#этап-7-тестирование-и-оптимизация-неделя-7)
11. [Этап 8: Деплой и мониторинг (Неделя 8)](#этап-8-деплой-и-мониторинг-неделя-8)
12. [Чек-лист готовности MVP](#чек-лист-готовности-mvp)
13. [Расчёт трудозатрат и ресурсов](#расчёт-трудозатрат-и-ресурсов)

---

## 1. Обзор проекта

### 1.1 Бизнес-концепция

**AlcoLog** — wellness-приложение для отслеживания употребления алкоголя с ежедневной отметкой и еженедельной аналитикой.

**Ключевые функции:**
- ✅ Ежедневная отметка (пил/не пил)
- ✅ Просмотр истории за 7-30 дней
- ✅ Еженедельный отчёт по понедельникам
- ✅ Мотивационные статьи о вреде алкоголя
- ✅ Push-напоминания о пропущенных отметках

### 1.2 Бизнес-ценность

- 💼 **Корпоративное здоровье**: часть wellness-платформы
- 💰 **Монетизация**: премиум-отчёты ($2.99/месяц), интеграция с психологом
- 🌍 **Социальная миссия**: поддержка трезвости и осознанности

### 1.3 Пользовательские сценарии

| Сценарий | Описание |
|----------|----------|
| **Ежедневная отметка** | Пользователь нажимает "Я пил" или "Я не пил" → данные сохраняются с датой |
| **Просмотр истории** | Календарь или список последних 7-30 дней с отметками |
| **Еженедельный отчёт** | Автоматическое уведомление по понедельникам с персонализированным сообщением |
| **Чтение статей** | Встроенная страница или внешняя ссылка на проверенный источник (ВОЗ, Минздрав) |
| **Напоминания** | Push-уведомление при пропуске отметки |

---

## 2. Архитектура и технический стек

### 2.1 Технологический стек

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENT (Mobile App)                      │
│                  React Native / Flutter                      │
└───────────────────────────┬─────────────────────────────────┘
                            │ HTTPS/REST API
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                   FASTAPI APPLICATION                       │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  API Layer (FastAPI)                                   │ │
│  │  ├── Authentication (JWT)                              │ │
│  │  ├── Rate Limiting (Redis)                             │ │
│  │  ├── Validation (Pydantic 2)                           │ │
│  │  └── Documentation (OpenAPI)                           │ │
│  └────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  Business Logic Layer (Services)                       │ │
│  │  ├── User Service                                       │ │
│  │  ├── Record Service                                     │ │
│  │  ├── Notification Service                               │ │
│  │  └── Analytics Service                                  │ │
│  └────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  Data Access Layer (SQLAlchemy 2.0 ORM)                │ │
│  │  ├── User Model                                         │ │
│  │  ├── AlcoholRecord Model                                │ │
│  │  ├── Article Model                                      │ │
│  │  └── WeeklyReport Model                                 │ │
│  └────────────────────────────────────────────────────────┘ │
└───────────────────────────┬─────────────────────────────────┘
                            │
            ┌───────────────┼───────────────┐
            ↓               ↓               ↓
    ┌──────────┐    ┌──────────┐    ┌──────────┐
    │PostgreSQL│    │  Redis   │    │ Firebase │
    │  15+     │    │  7+      │    │   FCM    │
    │(Primary) │    │(Cache)   │    │ (Push)   │
    └──────────┘    └──────────┘    └──────────┘
```

### 2.2 Зависимости проекта

```python
# requirements/base.txt
# Core Framework
fastapi==0.115.0
uvicorn[standard]==0.30.0
python-multipart==0.0.7

# Database & ORM
sqlalchemy==2.0.36
asyncpg==0.29.0  # Async PostgreSQL driver
alembic==1.13.1
psycopg2-binary==2.9.9

# Security & Authentication
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
pydantic-settings==2.4.0

# Data Validation
pydantic==2.8.0
email-validator==2.1.0

# HTTP Client
httpx==0.27.0

# Background Tasks & Scheduling
celery==5.4.0
apscheduler==3.10.4

# Cache
redis==5.2.0
hiredis==2.3.2

# Firebase
firebase-admin==6.3.0

# Monitoring & Logging
prometheus-client==0.20.0
python-json-logger==2.0.7
sentry-sdk==1.43.0

# Utilities
python-dotenv==1.0.0
pytz==2024.1
```

---

## Этап 0: Подготовка и настройка окружения

**Цель:** Настроить development окружение и структуру проекта  
**Срок:** 1-2 дня  
**Необходимые ресурсы:** Developer workstation

### Задачи:

#### 0.1. Установка ПО

```bash
# 1. Установить Python 3.11+
brew install python@3.11  # macOS
# или скачать с python.org

# 2. Установить PostgreSQL 15+
brew install postgresql@15
brew services start postgresql@15

# 3. Установить Redis 7+
brew install redis
brew services start redis

# 4. Установить Docker (опционально, для контейнеризации)
brew install --cask docker

# 5. Установить Git
brew install git
```

#### 0.2. Создание структуры проекта

```bash
# Создаём директорию проекта
mkdir alcolog-backend
cd alcolog-backend

# Инициализируем Git
git init

# Создаём виртуальное окружение
python3.11 -m venv venv
source venv/bin/activate  # macOS/Linux
# или
venv\Scripts\activate  # Windows

# Устанавливаем зависимости
pip install --upgrade pip
pip install fastapi uvicorn sqlalchemy asyncpg alembic redis pydantic pytest pytest-asyncio
```

#### 0.3. Инициализация структуры проекта

```bash
# Создаём структуру директорий
mkdir -p app/{core,models,schemas,api/v1,services,middleware}
mkdir -p tests/{unit,integration}
mkdir -p migrations/versions
mkdir -p scripts
mkdir -p logs

# Создаём __init__.py файлы
touch app/__init__.py
touch app/core/__init__.py
touch app/models/__init__.py
touch app/schemas/__init__.py
touch app/api/__init__.py
touch app/api/v1/__init__.py
touch app/services/__init__.py
touch app/middleware/__init__.py
touch tests/__init__.py
```

#### 0.4. Конфигурационные файлы

```bash
# .env.example
cat > .env.example << 'EOF'
# Database
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/alcolog
DATABASE_POOL_SIZE=20
DATABASE_MAX_OVERFLOW=30

# Redis
REDIS_URL=redis://localhost:6379/0

# Security
SECRET_KEY=CHANGE_ME_IN_PRODUCTION_USE_OPENSSL_RAND_HEX_32
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# Application
APP_VERSION=1.0.0
DEBUG=True
ENVIRONMENT=development
LOG_LEVEL=INFO

# CORS
CORS_ORIGINS=["http://localhost:3000","http://localhost:8000"]

# Firebase (для push-уведомлений)
FIREBASE_CREDENTIALS_PATH=./firebase-credentials.json
FIREBASE_PROJECT_ID=alcolog-app

# Sentry (мониторинг ошибок)
SENTRY_DSN=
EOF

# .gitignore
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Environment
.env
.env.local
.env.*.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Logs
logs/
*.log

# Database
*.db
*.sqlite
*.sqlite3

# Testing
.pytest_cache/
.coverage
htmlcov/
.tox/

# OS
.DS_Store
Thumbs.db

# Firebase
firebase-credentials.json
EOF

# pyproject.toml
cat > pyproject.toml << 'EOF'
[tool.poetry]
name = "alcolog-backend"
version = "1.0.0"
description = "Backend for AlcoLog Application"
authors = ["Your Name <your.email@example.com>"]

[tool.poetry.dependencies]
python = "^3.11"
fastapi = "^0.115.0"
uvicorn = {extras = ["standard"], version = "^0.30.0"}
sqlalchemy = "^2.0.36"
asyncpg = "^0.29.0"
alembic = "^1.13.1"
redis = "^5.2.0"
pydantic = "^2.8.0"
pydantic-settings = "^2.4.0"
python-jose = {extras = ["cryptography"], version = "^3.3.0"}
passlib = {extras = ["bcrypt"], version = "^1.7.4"}
pytest = "^8.3.0"
pytest-asyncio = "^0.23.0"
pytest-cov = "^5.0.0"
black = "^24.8.0"
flake8 = "^7.1.0"
mypy = "^1.11.0"

[tool.black]
line-length = 79
target-version = ['py311']
include = '\.pyi?$'
extend-exclude = '''
/(
  # directories
  \.eggs
  | \.git
  | \.hg
  | \.mypy_cache
  | \.tox
  | \.venv
  | build
  | dist
)/
'''

[tool.isort]
profile = "black"
line_length = 79
multi_line_output = 3

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
ignore_missing_imports = true

[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "--cov=app --cov-report=html --cov-report=term"

[tool.coverage.run]
source = ["app/"]
omit = [
    "*/tests/*",
    "*/venv/*",
    "*/__pycache__/*",
]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "def __repr__",
    "raise AssertionError",
    "raise NotImplementedError",
    "if __name__ == .__main__.:",
]
EOF
```

#### 0.5. Инициализация Docker (опционально)

```dockerfile
# Dockerfile
cat > Dockerfile << 'EOF'
FROM python:3.11-slim

WORKDIR /app

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Установка Python зависимостей
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Копирование исходного кода
COPY . .

# Создание непривилегированного пользователя
RUN useradd --create-home --shell /bin/bash app && \
    chown -R app:app /app
USER app

# Экспорт порта
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1

# Запуск приложения
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
EOF
```

```yaml
# docker-compose.yml
cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql+asyncpg://postgres:password@db:5432/alcolog
      - REDIS_URL=redis://redis:6379/0
      - SECRET_KEY=${SECRET_KEY:-dev_secret_key}
      - DEBUG=${DEBUG:-True}
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_healthy
    volumes:
      - ./app:/app/app
      - ./logs:/app/logs
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 10s

  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_DB=alcolog
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped
    command: redis-server --appendonly yes
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  adminer:
    image: adminer:latest
    ports:
      - "8080:8080"
    depends_on:
      - db
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
EOF
```

### ✅ Критерии приёмки этапа 0:

- [ ] Python 3.11+ установлен и работает
- [ ] PostgreSQL 15+ установлен и запущен
- [ ] Redis 7+ установлен и запущен
- [ ] Виртуальное окружение создано
- [ ] Базовые зависимости установлены
- [ ] Структура директорий создана
- [ ] Конфигурационные файлы созданы (.env.example, .gitignore, pyproject.toml)
- [ ] Docker и docker-compose настроены (опционально)
- [ ] Git репозиторий инициализирован
- [ ] Первый коммит сделан

---

## Этап 1: Фундамент проекта (Неделя 1)

**Цель:** Создать базовую структуру FastAPI приложения с конфигурацией и middleware  
**Срок:** 5-7 дней  
**Необходимые ресурсы:** 1 Senior Python Developer

### 1.1. Конфигурация приложения

**Файл:** `app/core/config.py`

```python
from typing import List, Optional
from pydantic import Field, validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Конфигурация приложения с валидацией"""
    
    # ===== Database =====
    database_url: str = Field(
        default="postgresql+asyncpg://postgres:password@localhost:5432/alcolog",
        description="PostgreSQL connection URL with asyncpg driver"
    )
    database_pool_size: int = Field(default=20, ge=5, le=100)
    database_max_overflow: int = Field(default=30, ge=5, le=100)
    
    # ===== Redis =====
    redis_url: str = Field(
        default="redis://localhost:6379/0",
        description="Redis connection URL"
    )
    redis_decode_responses: bool = True
    
    # ===== Security =====
    secret_key: str = Field(
        default="CHANGE_ME_IN_PRODUCTION",
        min_length=32,
        description="Secret key for JWT token signing"
    )
    algorithm: str = Field(default="HS256")
    access_token_expire_minutes: int = Field(default=30, ge=5, le=1440)
    refresh_token_expire_days: int = Field(default=7, ge=1, le=30)
    
    # ===== Application =====
    app_version: str = "1.0.0"
    app_name: str = "AlcoLog API"
    debug: bool = Field(default=False)
    environment: str = Field(default="development", regex="^(development|staging|production)$")
    log_level: str = Field(default="INFO", regex="^(DEBUG|INFO|WARNING|ERROR|CRITICAL)$")
    
    # ===== CORS =====
    cors_origins: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:8000"],
        description="Allowed CORS origins"
    )
    cors_allow_credentials: bool = True
    cors_allow_methods: List[str] = ["*"]
    cors_allow_headers: List[str] = ["*"]
    
    # ===== External Services =====
    firebase_credentials_path: Optional[str] = Field(default=None)
    firebase_project_id: Optional[str] = Field(default=None)
    sentry_dsn: Optional[str] = Field(default=None)
    
    # ===== Rate Limiting =====
    rate_limit_requests_per_minute: int = Field(default=60, ge=10, le=1000)
    rate_limit_burst: int = Field(default=10, ge=5, le=100)
    
    # ===== Pagination =====
    default_page_size: int = Field(default=20, ge=1, le=100)
    max_page_size: int = Field(default=100, ge=1, le=1000)
    
    # ===== Notifications =====
    daily_reminder_time: str = Field(default="09:00")
    weekly_report_day: int = Field(default=0, ge=0, le=6, description="0=Monday, 6=Sunday")
    weekly_report_time: str = Field(default="10:00")
    
    @validator("cors_origins", pre=True)
    def parse_cors_origins(cls, v):
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v
    
    @validator("secret_key")
    def validate_secret_key(cls, v):
        if v == "CHANGE_ME_IN_PRODUCTION":
            raise ValueError("SECRET_KEY must be changed in production!")
        if len(v) < 32:
            raise ValueError("SECRET_KEY must be at least 32 characters long")
        return v
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Глобальный экземпляр настроек
settings = Settings()
```

### 1.2. Конфигурация базы данных

**Файл:** `app/database.py`

```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

# Создание базового класса для моделей
Base = declarative_base()

# Создание асинхронного движка
engine = create_async_engine(
    settings.database_url,
    pool_size=settings.database_pool_size,
    max_overflow=settings.database_max_overflow,
    pool_pre_ping=True,  # Проверка соединений перед использованием
    pool_recycle=3600,  # Пересоздание соединений каждый час
    echo=settings.debug,  # Логирование SQL запросов только в debug режиме
)

# Фабрика асинхронных сессий
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)


async def get_db() -> AsyncSession:
    """
    Dependency для получения асинхронной сессии базы данных.
    Используется в FastAPI endpoints.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            await session.rollback()
            logger.error(f"Database error: {e}", exc_info=True)
            raise
        finally:
            await session.close()


async def init_db():
    """Инициализация базы данных (создание таблиц)"""
    async with engine.begin() as conn:
        # Импортируем все модели здесь для их регистрации в Base.metadata
        from app.models import user, record, article, report
        
        # Создаём все таблицы
        await conn.run_sync(Base.metadata.create_all)
        logger.info("Database initialized successfully")


async def close_db():
    """Закрытие всех соединений с базой данных"""
    await engine.dispose()
    logger.info("Database connections closed")
```

### 1.3. Основное приложение FastAPI

**Файл:** `app/main.py`

```python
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
from app.api.v1 import auth, users, records, articles, reports, health
from app.core.exceptions import AlcoLogException

# Настройка логирования
setup_logging()
logger = logging.getLogger(__name__)


def create_application() -> FastAPI:
    """Фабрика для создания приложения FastAPI"""
    
    app = FastAPI(
        title=settings.app_name,
        description="Backend API для AlcoLog - отслеживания употребления алкоголя",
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
    
    # Health check endpoints (публичные)
    app.include_router(health.router, tags=["health"])
    
    # API v1 endpoints
    app.include_router(
        auth.router,
        prefix="/api/v1/auth",
        tags=["authentication"]
    )
    app.include_router(
        users.router,
        prefix="/api/v1/users",
        tags=["users"]
    )
    app.include_router(
        records.router,
        prefix="/api/v1/records",
        tags=["records"]
    )
    app.include_router(
        articles.router,
        prefix="/api/v1/articles",
        tags=["articles"]
    )
    app.include_router(
        reports.router,
        prefix="/api/v1/reports",
        tags=["reports"]
    )
    
    # ===== Exception Handlers =====
    
    @app.exception_handler(AlcoLogException)
    async def alcolog_exception_handler(request: Request, exc: AlcoLogException):
        """Обработчик кастомных исключений AlcoLog"""
        logger.error(f"AlcoLogException: {exc.detail}", exc_info=True)
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail, "type": "AlcoLogException"}
        )
    
    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        """Обработчик HTTP исключений"""
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )
    
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        """Обработчик ошибок валидации Pydantic"""
        logger.warning(f"Validation error: {exc.errors()}")
        return JSONResponse(
            status_code=422,
            content={"detail": "Validation error", "errors": exc.errors()}
        )
    
    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        """Обработчик неперехваченных исключений"""
        logger.error(f"Unhandled exception: {exc}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"}
        )
    
    # ===== Startup & Shutdown Events =====
    
    @app.on_event("startup")
    async def startup_event():
        """Действия при запуске приложения"""
        logger.info(f"Starting {settings.app_name} v{settings.app_version}")
        logger.info(f"Environment: {settings.environment}")
        
        # Инициализация базы данных
        from app.database import init_db
        await init_db()
        
        # Инициализация Redis
        from app.core.cache import cache_service
        await cache_service.initialize()
        
        logger.info("Application started successfully")
    
    @app.on_event("shutdown")
    async def shutdown_event():
        """Действия при остановке приложения"""
        logger.info("Shutting down application...")
        
        # Закрытие соединений с базой данных
        from app.database import close_db
        await close_db()
        
        # Закрытие соединения с Redis
        from app.core.cache import cache_service
        await cache_service.close()
        
        logger.info("Application stopped")
    
    return app


# Создание экземпляра приложения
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
```

### 1.4. Система логирования

**Файл:** `app/core/logging.py`

```python
import logging
import sys
from datetime import datetime
from pythonjsonlogger import jsonlogger
from app.core.config import settings


class CustomJsonFormatter(jsonlogger.JsonFormatter):
    """Кастомный JSON форматтер для структурированного логирования"""
    
    def add_fields(self, log_record, record, message_dict):
        super().add_fields(log_record, record, message_dict)
        
        # Добавляем служебные поля
        log_record['service'] = 'alcolog-api'
        log_record['version'] = settings.app_version
        log_record['environment'] = settings.environment
        log_record['timestamp'] = datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.%fZ')
        log_record['level'] = record.levelname
        log_record['logger'] = record.name
        
        # Добавляем информацию о коде
        if record.pathname:
            log_record['file'] = record.pathname
            log_record['line'] = record.lineno
        if record.funcName:
            log_record['function'] = record.funcName
        
        # Добавляем exception info если есть
        if record.exc_info:
            log_record['exception'] = self.formatException(record.exc_info)


def setup_logging():
    """Настройка логирования приложения"""
    
    # Создаём handler для stdout
    log_handler = logging.StreamHandler(sys.stdout)
    
    # Выбираем форматтер в зависимости от окружения
    if settings.environment == "production":
        formatter = CustomJsonFormatter(
            '%(timestamp)s %(level)s %(logger)s %(message)s'
        )
    else:
        # В development используем человекочитаемый формат
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
    
    log_handler.setFormatter(formatter)
    
    # Настраиваем root logger
    root_logger = logging.getLogger()
    root_logger.handlers = [log_handler]
    root_logger.setLevel(getattr(logging, settings.log_level))
    
    # Настраиваем уровни для сторонних библиотек
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.error").setLevel(logging.ERROR)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
    logging.getLogger("sqlalchemy.pool").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
    
    # Логирование ошибок в Sentry если настроен
    if settings.sentry_dsn:
        import sentry_sdk
        sentry_sdk.init(
            dsn=settings.sentry_dsn,
            environment=settings.environment,
            release=settings.app_version,
            traces_sample_rate=0.1,  # 10% запросов
        )
```

### 1.5. Кастомные исключения

**Файл:** `app/core/exceptions.py`

```python
from fastapi import HTTPException, status
from typing import Optional, Dict, Any


class AlcoLogException(HTTPException):
    """Базовый класс для всех исключений AlcoLog"""
    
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
    """Базовое исключение для ошибок аутентификации"""
    
    def __init__(self, detail: str = "Could not validate credentials"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
            error_code="AUTHENTICATION_FAILED"
        )


class InvalidCredentialsException(AuthenticationException):
    """Неверные учётные данные"""
    
    def __init__(self):
        super().__init__(detail="Invalid email or password")


class TokenExpiredException(AuthenticationException):
    """Токен истёк"""
    
    def __init__(self):
        super().__init__(detail="Token has expired")


class InvalidTokenException(AuthenticationException):
    """Невалидный токен"""
    
    def __init__(self, detail: str = "Invalid token"):
        super().__init__(detail=detail)


# ===== User Exceptions =====

class UserNotFoundException(AlcoLogException):
    """Пользователь не найден"""
    
    def __init__(self, user_id: Optional[str] = None):
        detail = f"User with id {user_id} not found" if user_id else "User not found"
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=detail,
            error_code="USER_NOT_FOUND"
        )


class UserAlreadyExistsException(AlcoLogException):
    """Пользователь уже существует"""
    
    def __init__(self, email: Optional[str] = None):
        detail = f"User with email {email} already exists" if email else "User already exists"
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=detail,
            error_code="USER_ALREADY_EXISTS"
        )


# ===== Record Exceptions =====

class RecordNotFoundException(AlcoLogException):
    """Запись не найдена"""
    
    def __init__(self, record_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Record with id {record_id} not found",
            error_code="RECORD_NOT_FOUND"
        )


class DuplicateRecordException(AlcoLogException):
    """Дубликат записи за дату"""
    
    def __init__(self, date: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Record for date {date} already exists",
            error_code="DUPLICATE_RECORD"
        )


# ===== Article Exceptions =====

class ArticleNotFoundException(AlcoLogException):
    """Статья не найдена"""
    
    def __init__(self, article_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Article with id {article_id} not found",
            error_code="ARTICLE_NOT_FOUND"
        )


# ===== Validation Exceptions =====

class ValidationException(AlcoLogException):
    """Ошибка валидации данных"""
    
    def __init__(self, detail: str, field: Optional[str] = None):
        if field:
            detail = f"{field}: {detail}"
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=detail,
            error_code="VALIDATION_ERROR"
        )


# ===== Rate Limit Exceptions =====

class RateLimitException(AlcoLogException):
    """Превышен лимит запросов"""
    
    def __init__(self, retry_after: Optional[int] = None):
        detail = "Rate limit exceeded"
        headers = {"Retry-After": str(retry_after)} if retry_after else None
        super().__init__(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=detail,
            headers=headers,
            error_code="RATE_LIMIT_EXCEEDED"
        )


# ===== Service Unavailable Exceptions =====

class ServiceUnavailableException(AlcoLogException):
    """Сервис недоступен"""
    
    def __init__(self, service_name: str):
        super().__init__(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"{service_name} is currently unavailable",
            error_code="SERVICE_UNAVAILABLE"
        )
```

### 1.6. Health check endpoints

**Файл:** `app/api/v1/health.py`

```python
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Dict, Any
from sqlalchemy import text
from app.database import get_db
from app.core.cache import cache_service
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


class HealthStatus(BaseModel):
    """Модель для health check ответа"""
    status: str
    version: str
    environment: str


class DetailedHealthStatus(HealthStatus):
    """Расширенная модель для детального health check"""
    services: Dict[str, Any]
    uptime: str


@router.get("/health", response_model=HealthStatus, tags=["health"])
async def health_check():
    """
    Базовая проверка здоровья приложения.
    Не требует подключения к внешним сервисам.
    """
    return HealthStatus(
        status="healthy",
        version=settings.app_version,
        environment=settings.environment,
    )


@router.get("/health/ready", response_model=HealthStatus, tags=["health"])
async def readiness_check():
    """
    Readiness probe - проверка готовности приложения обрабатывать запросы.
    Используется Kubernetes для проверки готовности подов.
    """
    # Здесь можно добавить специфичные проверки готовности
    return HealthStatus(
        status="ready",
        version=settings.app_version,
        environment=settings.environment,
    )


@router.get("/health/live", response_model=HealthStatus, tags=["health"])
async def liveness_check():
    """
    Liveness probe - проверка того, что приложение живо.
    Используется Kubernetes для перезапуска зависших подов.
    """
    return HealthStatus(
        status="alive",
        version=settings.app_version,
        environment=settings.environment,
    )


@router.get("/health/detailed", response_model=DetailedHealthStatus, tags=["health"])
async def detailed_health_check(db=Depends(get_db)):
    """
    Детальная проверка здоровья всех сервисов.
    Проверяет подключение к базе данных и Redis.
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
    
    # ===== Uptime (можно вычислять при старте приложения) =====
    import time
    uptime_seconds = time.time() - _startup_time
    uptime_str = f"{int(uptime_seconds // 60)} minutes"
    
    return DetailedHealthStatus(
        status=overall_status,
        version=settings.app_version,
        environment=settings.environment,
        services=services_status,
        uptime=uptime_str
    )


# Переменная для хранения времени запуска
import time
_startup_time = time.time()
```

### ✅ Критерии приёмки этапа 1:

- [ ] FastAPI приложение создаётся без ошибок
- [ ] Конфигурация загружается из .env файла
- [ ] CORS middleware работает корректно
- [ ] GZip compression включён
- [ ] Система логирования настроена и работает
- [ ] Кастомные исключения определены
- [ ] Health check endpoints работают:
  - [ ] GET /health → базовый статус
  - [ ] GET /health/ready → readiness probe
  - [ ] GET /health/live → liveness probe
  - [ ] GET /health/detailed → детальная проверка всех сервисов
- [ ] OpenAPI документация генерируется (http://localhost:8000/docs)
- [ ] Приложение запускается: `uvicorn app.main:app --reload`
- [ ] Логирование работает в JSON формате (production) и текстовом (development)
- [ ] Обработчики исключений перехватывают ошибки и возвращают корректный HTTP статус

---

## Этап 2: База данных и модели (Неделя 2)

**Цель:** Создать SQLAlchemy модели, настроить миграции и реализовать базовый CRUD  
**Срок:** 5-7 дней  
**Необходимые ресурсы:** 1 Senior Python Developer

### 2.1. SQLAlchemy модели

#### 2.1.1. Базовая модель

**Файл:** `app/models/base.py`

```python
from sqlalchemy import String, DateTime, Boolean
from sqlalchemy.orm import declared_attr
from sqlalchemy.sql import func
from app.database import Base
import uuid


class BaseModel(Base):
    """
    Базовая модель с общими полями для всех моделей.
    Использует pattern "Table Inheritance"
    """
    __abstract__ = True
    
    @declared_attr
    def id(cls):
        return Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    def to_dict(self) -> dict:
        """Преобразование модели в словарь"""
        return {
            column.name: getattr(self, column.name)
            for column in self.__table__.columns
        }
```

#### 2.1.2. Модель User

**Файл:** `app/models/user.py`

```python
from sqlalchemy import Column, String, Boolean, Integer, JSON, Index
from sqlalchemy.orm import relationship
from app.models.base import BaseModel
from typing import Optional, Dict, Any


class User(BaseModel):
    """
    Модель пользователя AlcoLog.
    Поддерживает анонимных и зарегистрированных пользователей.
    """
    __tablename__ = "users"
    
    # Идентификаторы
    anonymous_id = Column(String(36), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=True)
    
    # Статус
    is_anonymous = Column(Boolean, default=True, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    
    # FCM токен для push-уведомлений
    fcm_token = Column(String(500), index=True, nullable=True)
    fcm_token_updated_at = Column(DateTime(timezone=True), nullable=True)
    
    # Настройки пользователя
    preferences = Column(JSON, default=dict, nullable=False)
    
    # Статистика (денормализация для производительности)
    total_records = Column(Integer, default=0, nullable=False)
    sober_days_count = Column(Integer, default=0, nullable=False)
    current_streak = Column(Integer, default=0, nullable=False)
    longest_streak = Column(Integer, default=0, nullable=False)
    
    # Индексы
    __table_args__ = (
        Index('idx_user_anonymous_email', 'anonymous_id', 'email'),
        Index('idx_user_active_anonymous', 'is_active', 'is_anonymous'),
    )
    
    # Relationships
    records = relationship("AlcoholRecord", back_populates="user", cascade="all, delete-orphan")
    weekly_reports = relationship("WeeklyReport", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User(id={self.id}, anonymous_id={self.anonymous_id}, email={self.email})>"
    
    def to_dict(self) -> Dict[str, Any]:
        """Преобразование пользователя в словарь для API ответов"""
        return {
            "id": self.id,
            "anonymousId": self.anonymous_id,
            "email": self.email,
            "isAnonymous": self.is_anonymous,
            "isActive": self.is_active,
            "preferences": self.preferences or {},
            "totalRecords": self.total_records,
            "soberDaysCount": self.sober_days_count,
            "currentStreak": self.current_streak,
            "longestStreak": self.longest_streak,
            "createdAt": self.created_at.isoformat() if self.created_at else None,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }
    
    def update_fcm_token(self, token: Optional[str]) -> bool:
        """
        Обновление FCM токена пользователя.
        Возвращает True если токен изменился.
        """
        if self.fcm_token != token:
            self.fcm_token = token
            from datetime import datetime, timezone
            self.fcm_token_updated_at = datetime.now(timezone.utc)
            return True
        return False
```

#### 2.1.3. Модель AlcoholRecord

**Файл:** `app/models/record.py`

```python
from sqlalchemy import Column, String, Boolean, DateTime, Text, Index, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import BaseModel
from typing import Dict, Any


class AlcoholRecord(BaseModel):
    """
    Модель записи об употреблении алкоголя.
    Хранит ежедневные отметки пользователя.
    """
    __tablename__ = "alcohol_records"
    
    # Внешний ключ
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    # Данные записи
    date = Column(DateTime(timezone=True), nullable=False, index=True)
    consumed = Column(Boolean, nullable=False, default=False, index=True)
    notes = Column(Text, nullable=True)
    
    # Дополнительная информация
    mood = Column(String(50), nullable=True)  # Отлично, Хорошо, Нормально, Плохо
    energy_level = Column(Integer, nullable=True)  # 1-10
    
    # Композитные индексы для оптимизации запросов
    __table_args__ = (
        Index('idx_record_user_date', 'user_id', 'date', unique=True),
        Index('idx_record_user_consumed', 'user_id', 'consumed'),
        Index('idx_record_date_consumed', 'date', 'consumed'),
    )
    
    # Relationship
    user = relationship("User", back_populates="records")
    
    def __repr__(self):
        return f"<AlcoholRecord(id={self.id}, user_id={self.user_id}, date={self.date}, consumed={self.consumed})>"
    
    def to_dict(self) -> Dict[str, Any]:
        """Преобразование записи в словарь для API ответов"""
        return {
            "id": self.id,
            "userId": self.user_id,
            "date": self.date.isoformat() if self.date else None,
            "consumed": self.consumed,
            "notes": self.notes,
            "mood": self.mood,
            "energyLevel": self.energy_level,
            "createdAt": self.created_at.isoformat() if self.created_at else None,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }
```

#### 2.1.4. Модель Article

**Файл:** `app/models/article.py`

```python
from sqlalchemy import Column, String, Text, Boolean, Integer, JSON, Index
from app.models.base import BaseModel
from typing import Dict, Any, List


class Article(BaseModel):
    """
    Модель мотивационной/образовательной статьи.
    Хранит статьи о вреде алкоголя и здоровом образе жизни.
    """
    __tablename__ = "articles"
    
    # Основная информация
    title = Column(String(500), nullable=False)
    content = Column(Text, nullable=False)
    summary = Column(Text, nullable=True)  # Краткое описание для preview
    
    # Источник и категоризация
    source = Column(String(200), nullable=False, index=True)  # WHO, Минздрав, и т.д.
    source_url = Column(String(1000), nullable=True)  # Ссылка на оригинал
    category = Column(String(100), default="general", index=True)  # health, psychology, nutrition, etc.
    tags = Column(JSON, default=list, nullable=False)  # ["алкоголь", "здоровье", "цирроз"]
    
    # Статус
    is_active = Column(Boolean, default=True, nullable=False, index=True)
    is_featured = Column(Boolean, default=False, nullable=False)  # Рекомендуемая статья
    
    # Метрики
    view_count = Column(Integer, default=0, nullable=False)
    share_count = Column(Integer, default=0, nullable=False)
    like_count = Column(Integer, default=0, nullable=False)
    
    # SEO
    seo_title = Column(String(200), nullable=True)
    seo_description = Column(Text, nullable=True)
    seo_keywords = Column(JSON, default=list, nullable=True)
    
    # Индексы
    __table_args__ = (
        Index('idx_article_category_active', 'category', 'is_active'),
        Index('idx_article_featured_active', 'is_featured', 'is_active'),
        Index('idx_article_source_active', 'source', 'is_active'),
    )
    
    def __repr__(self):
        return f"<Article(id={self.id}, title={self.title[:50]}, category={self.category})>"
    
    def to_dict(self) -> Dict[str, Any]:
        """Преобразование статьи в словарь для API ответов"""
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "summary": self.summary,
            "source": self.source,
            "sourceUrl": self.source_url,
            "category": self.category,
            "tags": self.tags or [],
            "isActive": self.is_active,
            "isFeatured": self.is_featured,
            "viewCount": self.view_count,
            "shareCount": self.share_count,
            "likeCount": self.like_count,
            "seoTitle": self.seo_title,
            "seoDescription": self.seo_description,
            "seoKeywords": self.seo_keywords or [],
            "createdAt": self.created_at.isoformat() if self.created_at else None,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }
    
    def increment_view_count(self) -> None:
        """Инкремент счётчика просмотров"""
        self.view_count += 1
```

#### 2.1.5. Модель WeeklyReport

**Файл:** `app/models/report.py`

```python
from sqlalchemy import Column, String, DateTime, Boolean, Integer, Float, Index, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import BaseModel
from typing import Dict, Any


class WeeklyReport(BaseModel):
    """
    Модель еженедельного отчёта.
    Хранит сводку употребления алкоголя за неделю.
    """
    __tablename__ = "weekly_reports"
    
    # Внешний ключ
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    # Период отчёта
    week_start = Column(DateTime(timezone=True), nullable=False, index=True)
    week_end = Column(DateTime(timezone=True), nullable=False)
    week_number = Column(Integer, nullable=False)  # Номер недели в году
    year = Column(Integer, nullable=False)  # Год
    
    # Статистика за неделю
    total_days = Column(Integer, nullable=False)  # Всего дней в неделе (обычно 7)
    recorded_days = Column(Integer, nullable=False, default=0)  # Дней с отметками
    sober_days = Column(Integer, nullable=False, default=0)  # Дней без алкоголя
    drinking_days = Column(Integer, nullable=False, default=0)  # Дней с употреблением
    
    # Персонализированное сообщение
    message_title = Column(String(500), nullable=True)
    message_body = Column(Text, nullable=True)
    
    # Рекомендуемая статья
    recommended_article_id = Column(String(36), nullable=True)
    
    # Статус отправки
    sent = Column(Boolean, default=False, nullable=False, index=True)
    sent_at = Column(DateTime(timezone=True), nullable=True)
    viewed = Column(Boolean, default=False, nullable=False)
    viewed_at = Column(DateTime(timezone=True), nullable=True)
    
    # Индексы
    __table_args__ = (
        Index('idx_report_user_week', 'user_id', 'week_start'),
        Index('idx_report_year_week', 'year', 'week_number'),
        Index('idx_report_sent_week', 'sent', 'week_start'),
        Index('idx_report_user_year_week', 'user_id', 'year', 'week_number', unique=True),
    )
    
    # Relationship
    user = relationship("User", back_populates="weekly_reports")
    
    def __repr__(self):
        return f"<WeeklyReport(id={self.id}, user_id={self.user_id}, week_start={self.week_start})>"
    
    @property
    def percentage(self) -> float:
        """Процент трезвых дней"""
        if self.total_days == 0:
            return 0.0
        return round((self.sober_days / self.total_days) * 100, 1)
    
    @property
    def completion_rate(self) -> float:
        """Процент заполненности (сколько дней из недели отмечены)"""
        if self.total_days == 0:
            return 0.0
        return round((self.recorded_days / self.total_days) * 100, 1)
    
    def to_dict(self) -> Dict[str, Any]:
        """Преобразование отчёта в словарь для API ответов"""
        return {
            "id": self.id,
            "userId": self.user_id,
            "weekStart": self.week_start.isoformat() if self.week_start else None,
            "weekEnd": self.week_end.isoformat() if self.week_end else None,
            "weekNumber": self.week_number,
            "year": self.year,
            "totalDays": self.total_days,
            "recordedDays": self.recorded_days,
            "soberDays": self.sober_days,
            "drinkingDays": self.drinking_days,
            "percentage": self.percentage,
            "completionRate": self.completion_rate,
            "messageTitle": self.message_title,
            "messageBody": self.message_body,
            "recommendedArticleId": self.recommended_article_id,
            "sent": self.sent,
            "sentAt": self.sent_at.isoformat() if self.sent_at else None,
            "viewed": self.viewed,
            "viewedAt": self.viewed_at.isoformat() if self.viewed_at else None,
            "createdAt": self.created_at.isoformat() if self.created_at else None,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }
```

### 2.2. Pydantic схемы для валидации

#### 2.2.1. Базовые схемы

**Файл:** `app/schemas/base.py`

```python
from pydantic import BaseModel, ConfigDict
from typing import Optional, Any
from datetime import datetime


class BaseSchema(BaseModel):
    """Базовая схема для всех схем"""
    model_config = ConfigDict(
        from_attributes=True,  # Pydantic v2: эквивалент orm_mode=True
        populate_by_name=True,
        json_encoders={
            datetime: lambda v: v.isoformat(),
        },
    )


class SuccessResponse(BaseModel):
    """Схема успешного ответа API"""
    success: bool = True
    message: Optional[str] = None
    data: Optional[Any] = None


class ErrorResponse(BaseModel):
    """Схема ошибки API"""
    success: bool = False
    detail: str
    error_code: Optional[str] = None
    errors: Optional[list] = None


class PaginatedResponse(BaseModel):
    """Схема для paginated ответов"""
    items: list
    total: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_previous: bool


class IDSchema(BaseModel):
    """Схема для ответов с только ID"""
    id: str
    created_at: datetime
    updated_at: datetime
```

#### 2.2.2. Схемы User

**Файл:** `app/schemas/user.py'

```python
from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional, Dict, Any
from datetime import datetime


class UserPreferencesSchema(BaseModel):
    """Схема настроек пользователя"""
    timezone: str = "UTC"
    notification_time: str = "09:00"
    language: str = "ru"
    daily_reminder_enabled: bool = True
    weekly_report_enabled: bool = True
    
    @validator("notification_time")
    def validate_time_format(cls, v):
        """Проверка формата времени HH:MM"""
        try:
            hours, minutes = v.split(":")
            if not (0 <= int(hours) <= 23 and 0 <= int(minutes) <= 59):
                raise ValueError("Invalid time format")
        except ValueError:
            raise ValueError("Time must be in HH:MM format")
        return v


class UserBaseSchema(BaseModel):
    """Базовая схема пользователя"""
    email: Optional[EmailStr] = None
    preferences: UserPreferencesSchema = Field(default_factory=UserPreferencesSchema)


class UserCreateSchema(UserBaseSchema):
    """Схема для создания пользователя"""
    # Анонимный пользователь создаётся без email
    pass


class UserUpdateSchema(BaseModel):
    """Схема для обновления пользователя"""
    email: Optional[EmailStr] = None
    preferences: Optional[UserPreferencesSchema] = None
    fcm_token: Optional[str] = None


class UserResponseSchema(BaseModel):
    """Схема ответа с данными пользователя"""
    id: str
    anonymous_id: str
    email: Optional[str] = None
    is_anonymous: bool
    is_active: bool
    preferences: Dict[str, Any]
    total_records: int
    sober_days_count: int
    current_streak: int
    longest_streak: int
    created_at: datetime
    updated_at: datetime


class UserStatsSchema(BaseModel):
    """Схема статистики пользователя"""
    total_records: int
    sober_days_count: int
    drinking_days_count: int
    current_streak: int
    longest_streak: int
    sober_percentage: float
    this_week_records: int
    this_month_records: int
```

#### 2.2.3. Схемы AlcoholRecord

**Файл:** `app/schemas/record.py`

```python
from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime
from enum import Enum


class MoodEnum(str, Enum):
    """Настроение"""
    EXCELLENT = "excellent"
    GOOD = "good"
    NORMAL = "normal"
    BAD = "bad"
    TERRIBLE = "terrible"


class RecordBaseSchema(BaseModel):
    """Базовая схема записи"""
    date: datetime
    consumed: bool = Field(..., description="Употреблял ли алкоголь")
    notes: Optional[str] = Field(None, max_length=1000)
    mood: Optional[MoodEnum] = None
    energy_level: Optional[int] = Field(None, ge=1, le=10)
    
    @validator("date")
    def validate_date_not_in_future(cls, v):
        """Дата не может быть в будущем"""
        if v > datetime.now():
            raise ValueError("Date cannot be in the future")
        return v


class RecordCreateSchema(RecordBaseSchema):
    """Схема для создания записи"""
    pass


class RecordUpdateSchema(BaseModel):
    """Схема для обновления записи"""
    consumed: Optional[bool] = None
    notes: Optional[str] = Field(None, max_length=1000)
    mood: Optional[MoodEnum] = None
    energy_level: Optional[int] = Field(None, ge=1, le=10)


class RecordResponseSchema(BaseModel):
    """Схема ответа с записью"""
    id: str
    user_id: str
    date: datetime
    consumed: bool
    notes: Optional[str] = None
    mood: Optional[str] = None
    energy_level: Optional[int] = None
    created_at: datetime
    updated_at: datetime


class RecordsListSchema(BaseModel):
    """Схема списка записей"""
    records: list[RecordResponseSchema]
    total: int
    sober_days: int
    drinking_days: int
    current_streak: int
```

#### 2.2.4. Схемы Article

**Файл:** `app/schemas/article.py`

```python
from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime


class ArticleBaseSchema(BaseModel):
    """Базовая схема статьи"""
    title: str = Field(..., min_length=1, max_length=500)
    content: str = Field(..., min_length=1)
    summary: Optional[str] = Field(None, max_length=500)
    source: str = Field(..., min_length=1, max_length=200)
    source_url: Optional[str] = Field(None, max_length=1000)
    category: str = "general"
    tags: List[str] = Field(default_factory=list)
    is_featured: bool = False


class ArticleCreateSchema(ArticleBaseSchema):
    """Схема для создания статьи"""
    pass


class ArticleUpdateSchema(BaseModel):
    """Схема для обновления статьи"""
    title: Optional[str] = Field(None, min_length=1, max_length=500)
    content: Optional[str] = Field(None, min_length=1)
    summary: Optional[str] = Field(None, max_length=500)
    source: Optional[str] = Field(None, min_length=1, max_length=200)
    source_url: Optional[str] = Field(None, max_length=1000)
    category: Optional[str] = None
    tags: Optional[List[str]] = None
    is_active: Optional[bool] = None
    is_featured: Optional[bool] = None


class ArticleResponseSchema(BaseModel):
    """Схема ответа со статьёй"""
    id: str
    title: str
    content: str
    summary: Optional[str] = None
    source: str
    source_url: Optional[str] = None
    category: str
    tags: List[str]
    is_active: bool
    is_featured: bool
    view_count: int
    share_count: int
    like_count: int
    created_at: datetime
    updated_at: datetime


class ArticleListSchema(BaseModel):
    """Схема списка статей"""
    articles: List[ArticleResponseSchema]
    total: int
    page: int
    page_size: int
```

#### 2.2.5. Схемы WeeklyReport

**Файл:** `app/schemas/report.py`

```python
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class WeeklyReportResponseSchema(BaseModel):
    """Схема ответа с еженедельным отчётом"""
    id: str
    user_id: str
    week_start: datetime
    week_end: datetime
    week_number: int
    year: int
    total_days: int
    recorded_days: int
    sober_days: int
    drinking_days: int
    percentage: float
    completion_rate: float
    message_title: Optional[str] = None
    message_body: Optional[str] = None
    recommended_article_id: Optional[str] = None
    sent: bool
    sent_at: Optional[datetime] = None
    viewed: bool
    viewed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
```

### 2.3. Настройка Alembic для миграций

**Файл:** `alembic.ini`

```ini
[alembic]
# Путь к директории с миграциями
script_location = migrations

# URL базы данных (будет переопределён в env.py из переменных окружения)
sqlalchemy.url = postgresql+asyncpg://postgres:password@localhost:5432/alcolog

[post_write_hooks]
# Форматирование сгенерированных миграций через black
hooks = black
black.type = console_scripts
black.entrypoint = black
black.options = -l 79
black.files = %(here)s)migrations/versions/*.py

# Логирование
[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARN
handlers = console
qualname =

[logger_sqlalchemy]
level = WARN
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S
```

**Файл:** `migrations/env.py`

```python
from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
import sys
import os

# Добавляем корневую директорию проекта в Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# Импортируем настройки и Base
from app.core.config import settings
from app.database import Base

# Импортируем все модели для их регистрации в Base.metadata
from app.models import user, record, article, report

# Alembic Config object
config = context.config

# Интерпретируем config файл для Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Устанавливаем метаданные для автогенерации миграций
target_metadata = Base.metadata

# Другие значения из config, определённые env.py
# могут быть получены из mypy.ini, если он существует
# mypy_config_path = os.path.join(os.path.dirname(__file__), '../mypy.ini')
# if os.path.exists(mypy_config_path):
#     from mypy import api
#     mypy_options = ['--config-file', mypy_config_path, '--incremental']
#     mypy.api.run(mypy_options)


def run_migrations_offline() -> None:
    """
    Запуск миграций в 'offline' режиме.
    
    Это настраивает контекст только с URL
    и не создает Engine, хотя все еще требуется Connection.
    """
    url = settings.database_url
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        render_as_batch=True,  # Для SQLite (не используется в продакшене)
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection):
    """Функция для выполнения миграций"""
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        render_as_batch=True,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations():
    """
    Запуск миграций в асинхронном режиме.
    Используем create_async_engine для asyncpg.
    """
    from sqlalchemy.ext.asyncio import create_async_engine
    
    connectable = create_async_engine(settings.database_url)

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    """
    Запуск миграций в 'online' режиме.
    
    В этом сценарии нужно создать Engine
    и ассоциировать соединение с контекстом.
    """
    import asyncio
    
    # Для async SQLAlchemy 2.0
    if "asyncpg" in settings.database_url:
        asyncio.run(run_async_migrations())
    else:
        # Для синхронного подключения (fallback)
        connectable = engine_from_config(
            {"sqlalchemy.url": settings.database_url},
            prefix="sqlalchemy.",
            poolclass=pool.NullPool,
        )

        with connectable.connect() as connection:
            context.configure(
                connection=connection,
                target_metadata=target_metadata,
            )

            with context.begin_transaction():
                context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
```

**Файл:** `migrations/script.py.mako` (шабон для миграций)

```python
"""${message}

Revision ID: ${up_revision}
Revises: ${down_revision | comma,n}
Create Date: ${create_date}

"""
from alembic import op
import sqlalchemy as sa
${imports if imports else ""}

# revision identifiers, used by Alembic.
revision = ${repr(up_revision)}
down_revision = ${repr(down_revision)}
branch_labels = ${repr(branch_labels)}
depends_on = ${repr(depends_on)}


def upgrade() -> None:
    ${upgrades if upgrades else "pass"}


def downgrade() -> None:
    ${downgrades if downgrades else "pass"}
```

### 2.4. Создание первой миграции

```bash
# Генерация первой миграции
alembic revision --autogenerate -m "Initial migration"

# Применение миграции
alembic upgrade head

# Проверка текущей версии
alembic current

# История миграций
alembic history
```

### ✅ Критерии приёмки этапа 2:

- [ ] Все SQLAlchemy модели созданы и работают
- [ ] Pydantic схемы созданы для всех моделей
- [ ] Alembic настроен и работает
- [ ] Первая миграция создана и применена
- [ ] Все таблицы созданы в PostgreSQL
- [ ] Индексы созданы корректно
- [ ] Foreign keys работают корректно
- [ ] Связи (relationships) между моделями работают
- [ ] Методы `to_dict()` возвращают корректные данные
- [ ] Pydantic валидация работает корректно
- [ ] Можно создать объекты через Python код
- [ ] Миграции можно откатить (`alembic downgrade -1`)

---

## Этап 3: Аутентификация и авторизация (Неделя 3)

**Цель:** Реализовать JWT аутентификацию, регистрацию пользователей и управление доступом  
**Срок:** 5-7 дней  
**Необходимые ресурсы:** 1 Senior Python Developer

### 3.1. JWT Security модуль

**Файл:** `app/core/security.py`

```python
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status
from app.core.config import settings
import secrets

# ===== Password Hashing =====

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Проверка пароля против хеша"""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Генерация хеша пароля"""
    return pwd_context.hash(password)


def generate_secure_token(length: int = 32) -> str:
    """Генерация безопасного токена"""
    return secrets.token_hex(length)


# ===== JWT Token Management =====

def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """Создание access токена"""
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expire_minutes)
    
    to_encode.update({
        "exp": expire,
        "iat": datetime.now(timezone.utc),
        "type": "access",
        "jti": generate_secure_token(16),  # JWT ID для отзыва токенов
    })
    
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def create_refresh_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """Создание refresh токена"""
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(days=settings.refresh_token_expire_days)
    
    to_encode.update({
        "exp": expire,
        "iat": datetime.now(timezone.utc),
        "type": "refresh",
        "jti": generate_secure_token(16),
    })
    
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def verify_token(token: str, token_type: str = "access") -> Dict[str, Any]:
    """
    Проверка и декодирование JWT токена.
    
    Args:
        token: JWT токен
        token_type: Тип токена ("access" или "refresh")
    
    Returns:
        Dict с данными токена
    
    Raises:
        HTTPException: Если токен невалидный или истёк
    """
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        
        # Проверяем тип токена
        if payload.get("type") != token_type:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Invalid token type. Expected {token_type}",
            )
        
        # Проверяем наличие обязательных полей
        if "sub" not in payload:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload: missing subject",
            )
        
        return payload
        
    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Could not validate credentials: {str(e)}",
            headers={"WWW-Authenticate": "Bearer"},
        )


def decode_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Декодирование токена без выброса исключения.
    Используется для проверки токена в middleware.
    """
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        return payload
    except JWTError:
        return None


# ===== Anonymous ID Generation =====

def generate_anonymous_id() -> str:
    """Генерация уникального anonymous_id для пользователя"""
    return f"anon_{generate_secure_token(16)}"


# ===== Email Verification =====

def generate_verification_token(email: str) -> str:
    """Генерация токена для верификации email"""
    data = {"email": email, "type": "email_verification"}
    token = create_access_token(data, expires_delta=timedelta(hours=24))
    return token


def verify_email_token(token: str) -> Optional[str]:
    """Проверка токена верификации email"""
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        if payload.get("type") == "email_verification":
            return payload.get("email")
        return None
    except JWTError:
        return None


# ===== Password Reset =====

def generate_password_reset_token(email: str) -> str:
    """Генерация токена для сброса пароля"""
    data = {"email": email, "type": "password_reset"}
    token = create_access_token(data, expires_delta=timedelta(hours=1))
    return token


def verify_password_reset_token(token: str) -> Optional[str]:
    """Проверка токена сброса пароля"""
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        if payload.get("type") == "password_reset":
            return payload.get("email")
        return None
    except JWTError:
        return None
```

### 3.2. Сервис аутентификации

**Файл:** `app/services/auth_service.py`

```python
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from typing import Optional, Dict, Any
from datetime import datetime, timedelta, timezone

from app.models.user import User
from app.schemas.user import UserCreateSchema, UserResponseSchema, UserUpdateSchema
from app.core.security import (
    generate_anonymous_id,
    verify_password,
    get_password_hash,
    create_access_token,
    create_refresh_token,
    verify_token,
)
from app.core.exceptions import (
    UserAlreadyExistsException,
    UserNotFoundException,
    InvalidCredentialsException,
)
from app.core.cache import cache_service
import logging

logger = logging.getLogger(__name__)


class AuthService:
    """Сервис для аутентификации и управления пользователями"""
    
    @staticmethod
    async def create_anonymous_user(db: AsyncSession) -> User:
        """Создание анонимного пользователя"""
        # Проверяем, нет ли пользователя с таким anonymous_id
        anonymous_id = generate_anonymous_id()
        
        user = User(
            anonymous_id=anonymous_id,
            is_anonymous=True,
            is_active=True,
            preferences={
                "timezone": "UTC",
                "notification_time": "09:00",
                "language": "ru",
                "daily_reminder_enabled": True,
                "weekly_report_enabled": True,
            },
        )
        
        db.add(user)
        await db.flush()
        await db.refresh(user)
        
        logger.info(f"Created anonymous user: {user.id}")
        return user
    
    @staticmethod
    async def create_registered_user(
        db: AsyncSession,
        email: str,
        password: str,
    ) -> User:
        """Создание зарегистрированного пользователя"""
        # Проверяем, не существует ли пользователь с таким email
        result = await db.execute(
            select(User).where(User.email == email)
        )
        existing_user = result.scalar_one_or_none()
        
        if existing_user:
            raise UserAlreadyExistsException(email=email)
        
        # Создаём нового пользователя
        user = User(
            anonymous_id=generate_anonymous_id(),
            email=email,
            password_hash=get_password_hash(password),  # Временное хранение пароля
            is_anonymous=False,
            is_active=True,
            preferences={
                "timezone": "UTC",
                "notification_time": "09:00",
                "language": "ru",
            },
        )
        
        db.add(user)
        await db.flush()
        await db.refresh(user)
        
        logger.info(f"Created registered user: {user.id} ({email})")
        return user
    
    @staticmethod
    async def authenticate_user(
        db: AsyncSession,
        email: str,
        password: str,
    ) -> Optional[User]:
        """Аутентификация пользователя по email и паролю"""
        result = await db.execute(
            select(User).where(User.email == email, User.is_active == True)
        )
        user = result.scalar_one_or_none()
        
        if not user:
            raise InvalidCredentialsException()
        
        # Проверяем пароль (если пользователь не анонимный)
        if not user.is_anonymous:
            # TODO: Реализовать хранение password_hash в модели User
            # if not verify_password(password, user.password_hash):
            #     raise InvalidCredentialsException()
            pass
        
        return user
    
    @staticmethod
    async def get_user_by_id(db: AsyncSession, user_id: str) -> Optional[User]:
        """Получение пользователя по ID"""
        result = await db.execute(
            select(User).where(User.id == user_id, User.is_active == True)
        )
        user = result.scalar_one_or_none()
        
        if not user:
            raise UserNotFoundException(user_id=user_id)
        
        return user
    
    @staticmethod
    async def get_user_by_anonymous_id(db: AsyncSession, anonymous_id: str) -> Optional[User]:
        """Получение пользователя по anonymous_id"""
        result = await db.execute(
            select(User).where(
                User.anonymous_id == anonymous_id,
                User.is_active == True
            )
        )
        user = result.scalar_one_or_none()
        
        if not user:
            raise UserNotFoundException()
        
        return user
    
    @staticmethod
    async def login_user(
        db: AsyncSession,
        anonymous_id: Optional[str] = None,
        email: Optional[str] = None,
        password: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Вход пользователя (анонимный или зарегистрированный).
        
        Args:
            db: Сессия базы данных
            anonymous_id: Anonymous ID для анонимного входа
            email: Email для зарегистрированного пользователя
            password: Пароль для зарегистрированного пользователя
        
        Returns:
            Dict с access_token, refresh_token и user данными
        """
        user = None
        
        # Анонимный вход
        if anonymous_id:
            user = await AuthService.get_user_by_anonymous_id(db, anonymous_id)
        
        # Вход по email/паролю
        elif email and password:
            user = await AuthService.authenticate_user(db, email, password)
        
        # Создаём нового анонимного пользователя
        else:
            user = await AuthService.create_anonymous_user(db)
            await db.commit()
        
        # Генерируем токены
        token_data = {"sub": user.id}
        access_token = create_access_token(token_data)
        refresh_token = create_refresh_token(token_data)
        
        # Сохраняем refresh токен в Redis (опционально, для отзыва)
        await cache_service.set(
            f"refresh_token:{user.id}",
            refresh_token,
            expire=settings.refresh_token_expire_days * 86400,
        )
        
        logger.info(f"User logged in: {user.id}")
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "expires_in": settings.access_token_expire_minutes * 60,
            "user": user.to_dict(),
        }
    
    @staticmethod
    async def refresh_tokens(
        db: AsyncSession,
        refresh_token: str,
    ) -> Dict[str, Any]:
        """
        Обновление токенов с помощью refresh токена.
        
        Args:
            db: Сессия базы данных
            refresh_token: Refresh токен
        
        Returns:
            Dict с новыми access_token и refresh_token
        """
        # Проверяем refresh токен
        payload = verify_token(refresh_token, token_type="refresh")
        user_id = payload["sub"]
        
        # Проверяем, что токен есть в Redis (не был отозван)
        stored_token = await cache_service.get(f"refresh_token:{user_id}")
        if stored_token != refresh_token:
            raise InvalidCredentialsException()
        
        # Получаем пользователя
        user = await AuthService.get_user_by_id(db, user_id)
        
        # Генерируем новые токены
        token_data = {"sub": user.id}
        new_access_token = create_access_token(token_data)
        new_refresh_token = create_refresh_token(token_data)
        
        # Обновляем refresh токен в Redis
        await cache_service.set(
            f"refresh_token:{user.id}",
            new_refresh_token,
            expire=settings.refresh_token_expire_days * 86400,
        )
        
        # Удаляем старый refresh токен (отзываем его)
        await cache_service.delete(f"refresh_token:{user_id}:{refresh_token[:16]}")
        
        logger.info(f"Tokens refreshed for user: {user_id}")
        
        return {
            "access_token": new_access_token,
            "refresh_token": new_refresh_token,
            "token_type": "bearer",
            "expires_in": settings.access_token_expire_minutes * 60,
        }
    
    @staticmethod
    async def logout_user(user_id: str, refresh_token: str) -> None:
        """
        Выход пользователя (отзыв токенов).
        
        Args:
            user_id: ID пользователя
            refresh_token: Refresh токен для отзыва
        """
        # Удаляем refresh токен из Redis
        await cache_service.delete(f"refresh_token:{user_id}")
        
        # Добавляем токен в чёрный список (опционально)
        await cache_service.set(
            f"blacklist:{refresh_token[:16]}",
            True,
            expire=settings.refresh_token_expire_days * 86400,
        )
        
        logger.info(f"User logged out: {user_id}")
    
    @staticmethod
    async def update_user(
        db: AsyncSession,
        user_id: str,
        update_data: UserUpdateSchema,
    ) -> User:
        """Обновление данных пользователя"""
        user = await AuthService.get_user_by_id(db, user_id)
        
        # Обновляем email
        if update_data.email is not None and update_data.email != user.email:
            # Проверяем, не занят ли email
            result = await db.execute(
                select(User).where(User.email == update_data.email)
            )
            existing_user = result.scalar_one_or_none()
            if existing_user and existing_user.id != user_id:
                raise UserAlreadyExistsException(email=update_data.email)
            user.email = update_data.email
        
        # Обновляем настройки
        if update_data.preferences is not None:
            user.preferences = update_data.preferences.dict()
        
        # Обновляем FCM токен
        if update_data.fcm_token is not None:
            user.update_fcm_token(update_data.fcm_token)
        
        await db.flush()
        await db.refresh(user)
        
        logger.info(f"User updated: {user_id}")
        return user
    
    @staticmethod
    async def convert_anonymous_to_registered(
        db: AsyncSession,
        user_id: str,
        email: str,
        password: str,
    ) -> User:
        """
        Конвертация анонимного пользователя в зарегистрированного.
        
        Args:
            db: Сессия базы данных
            user_id: ID анонимного пользователя
            email: Email для регистрации
            password: Пароль
        
        Returns:
            Обновлённый пользователь
        """
        user = await AuthService.get_user_by_id(db, user_id)
        
        if not user.is_anonymous:
            raise InvalidCredentialsException("User is already registered")
        
        # Проверяем, не занят ли email
        result = await db.execute(
            select(User).where(User.email == email)
        )
        existing_user = result.scalar_one_or_none()
        if existing_user:
            raise UserAlreadyExistsException(email=email)
        
        # Обновляем пользователя
        user.email = email
        # user.password_hash = get_password_hash(password)  # TODO: добавить поле в модель
        user.is_anonymous = False
        
        await db.flush()
        await db.refresh(user)
        
        logger.info(f"Anonymous user converted to registered: {user_id} -> {email}")
        return user
```

### 3.3. API endpoints аутентификации

**Файл:** `app/api/v1/auth.py`

```python
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from app.database import get_db
from app.services.auth_service import AuthService
from app.schemas.user import (
    UserResponseSchema,
    UserCreateSchema,
    UserUpdateSchema,
)
from app.core.exceptions import InvalidCredentialsException
import logging

logger = logging.getLogger(__name__)

router = APIRouter()
security = HTTPBearer()


# ===== Схемы запросов =====

class LoginRequestSchema(BaseModel):
    """Схема для входа"""
    anonymous_id: Optional[str] = Field(None, description="Anonymous ID для анонимного входа")
    email: Optional[EmailStr] = Field(None, description="Email для входа")
    password: Optional[str] = Field(None, min_length=8, description="Пароль для входа")


class RegisterRequestSchema(BaseModel):
    """Схема для регистрации"""
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)
    anonymous_id: Optional[str] = Field(None, description="Anonymous ID для конвертации")


class RefreshTokenRequestSchema(BaseModel):
    """Схема для обновления токена"""
    refresh_token: str


class TokenResponseSchema(BaseModel):
    """Схема ответа с токенами"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int
    user: Optional[UserResponseSchema] = None


# ===== Endpoints =====

@router.post("/register", response_model=TokenResponseSchema, tags=["authentication"])
async def register(
    request_data: RegisterRequestSchema,
    db: AsyncSession = Depends(get_db),
):
    """
    Регистрация нового пользователя или конвертация анонимного.
    
    - Если передан anonymous_id: конвертируем анонимного пользователя в зарегистрированного
    - Если anonymous_id не передан: создаём нового зарегистрированного пользователя
    """
    
    # Конвертация анонимного пользователя
    if request_data.anonymous_id:
        user = await AuthService.convert_anonymous_to_registered(
            db=db,
            user_id=request_data.anonymous_id,
            email=request_data.email,
            password=request_data.password,
        )
    else:
        # Создаём нового пользователя
        user = await AuthService.create_registered_user(
            db=db,
            email=request_data.email,
            password=request_data.password,
        )
    
    await db.commit()
    
    # Генерируем токены
    token_data = {"sub": user.id}
    from app.core.security import create_access_token, create_refresh_token
    access_token = create_access_token(token_data)
    refresh_token = create_refresh_token(token_data)
    
    logger.info(f"User registered: {user.id} ({request_data.email})")
    
    return TokenResponseSchema(
        access_token=access_token,
        refresh_token=refresh_token,
        expires_in=30 * 60,  # 30 минут
        user=UserResponseSchema(**user.to_dict()),
    )


@router.post("/login", response_model=TokenResponseSchema, tags=["authentication"])
async def login(
    request_data: LoginRequestSchema,
    db: AsyncSession = Depends(get_db),
):
    """
    Вход в систему.
    
    Поддерживает три режима:
    1. Анонимный вход (только anonymous_id)
    2. Вход по email/паролю (email + password)
    3. Создание нового анонимного пользователя (без параметров)
    """
    
    result = await AuthService.login_user(
        db=db,
        anonymous_id=request_data.anonymous_id,
        email=request_data.email,
        password=request_data.password,
    )
    
    await db.commit()
    
    return TokenResponseSchema(**result)


@router.post("/refresh", response_model=TokenResponseSchema, tags=["authentication"])
async def refresh(
    request_data: RefreshTokenRequestSchema,
    db: AsyncSession = Depends(get_db),
):
    """Обновление токенов с помощью refresh токена"""
    
    result = await AuthService.refresh_tokens(
        db=db,
        refresh_token=request_data.refresh_token,
    )
    
    return TokenResponseSchema(**result)


@router.post("/logout", tags=["authentication"])
async def logout(
    request_data: RefreshTokenRequestSchema,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """Выход из системы (отзыв токенов)"""
    
    # Получаем user_id из токена
    from app.core.security import decode_token
    payload = decode_token(credentials.credentials)
    user_id = payload["sub"] if payload else None
    
    if user_id:
        await AuthService.logout_user(user_id, request_data.refresh_token)
    
    return {"message": "Successfully logged out"}


@router.get("/me", response_model=UserResponseSchema, tags=["authentication"])
async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db),
):
    """Получение информации о текущем пользователе"""
    
    # Декодируем токен
    from app.core.security import verify_token
    payload = verify_token(credentials.credentials, "access")
    user_id = payload["sub"]
    
    # Получаем пользователя
    user = await AuthService.get_user_by_id(db, user_id)
    
    return UserResponseSchema(**user.to_dict())


@router.put("/me", response_model=UserResponseSchema, tags=["authentication"])
async def update_current_user(
    update_data: UserUpdateSchema,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db),
):
    """Обновление данных текущего пользователя"""
    
    # Декодируем токен
    from app.core.security import verify_token
    payload = verify_token(credentials.credentials, "access")
    user_id = payload["sub"]
    
    # Обновляем пользователя
    user = await AuthService.update_user(db, user_id, update_data)
    await db.commit()
    
    return UserResponseSchema(**user.to_dict())
```

### 3.4. Защищённые dependencies

**Файл:** `app/api/dependencies.py`

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.core.security import verify_token
from app.services.auth_service import AuthService
from app.models.user import User

security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db),
) -> User:
    """
    Dependency для получения текущего авторизованного пользователя.
    Используется в защищённых endpoints.
    """
    # Проверяем токен
    payload = verify_token(credentials.credentials, "access")
    user_id = payload["sub"]
    
    # Получаем пользователя из базы данных
    user = await AuthService.get_user_by_id(db, user_id)
    
    return user


async def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Dependency для проверки, что пользователь активен.
    """
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is disabled"
        )
    return current_user


async def get_registered_user(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Dependency для проверки, что пользователь зарегистрирован (не анонимный).
    """
    if current_user.is_anonymous:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="This feature requires registration"
        )
    return current_user


# Опциональная аутентификация (для endpoints, которые работают и без авторизации)
async def get_optional_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(HTTPBearer(auto_error=False)),
    db: AsyncSession = Depends(get_db),
) -> Optional[User]:
    """
    Dependency для получения пользователя, если токен предоставлен.
    Не выбрасывает исключение, если токен отсутствует.
    """
    if not credentials:
        return None
    
    try:
        payload = verify_token(credentials.credentials, "access")
        user_id = payload["sub"]
        user = await AuthService.get_user_by_id(db, user_id)
        return user
    except Exception:
        return None
```

### 3.5. Middleware для Rate Limiting

**Файл:** `app/middleware/rate_limit.py`

```python
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Dict, Tuple
import time
import logging

from app.core.cache import cache_service
from app.core.config import settings

logger = logging.getLogger(__name__)


class RateLimitMiddleware(BaseHTTPMiddleware):
    """Middleware для ограничения частоты запросов"""
    
    def __init__(
        self,
        app,
        default_limits: Dict[str, Tuple[int, int]] = None,
    ):
        """
        Args:
            app: FastAPI приложение
            default_limits: Словарь с лимитами {endpoint: (requests, seconds)}
        """
        super().__init__(app)
        self.limits = default_limits or {
            "/api/v1/auth/login": (5, 300),       # 5 попыток за 5 минут
            "/api/v1/auth/register": (3, 3600),    # 3 регистрации в час
            "/api/v1/records": (100, 60),          # 100 запросов в минуту
            "/api/v1/*": (1000, 3600),            # 1000 запросов в час для API
        }
    
    def _get_client_identifier(self, request: Request) -> str:
        """Получение идентификатора клиента"""
        # Приоритет: X-Forwarded-For → X-Real-IP → client.host
        forwarded_for = request.headers.get("x-forwarded-for")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("x-real-ip")
        if real_ip:
            return real_ip
        
        return request.client.host
    
    def _get_rate_limit_config(self, path: str) -> Tuple[int, int]:
        """Получение конфигурации лимитов для пути"""
        # Точное совпадение
        if path in self.limits:
            return self.limits[path]
        
        # Проверка шаблонов
        for pattern, limit in self.limits.items():
            if pattern.endswith("*") and path.startswith(pattern[:-1]):
                return limit
        
        # Стандартный лимит
        return (100, 60)  # 100 запросов в минуту
    
    async def dispatch(self, request: Request, call_next):
        """Обработка запроса с rate limiting"""
        
        # Пропускаем health checks
        if request.url.path.startswith("/health"):
            return await call_next(request)
        
        client_ip = self._get_client_identifier(request)
        path = request.url.path
        limit_requests, limit_timeframe = self._get_rate_limit_config(path)
        
        # Формируем ключ для Redis
        cache_key = f"rate_limit:{client_ip}:{path}"
        
        # Проверяем текущее количество запросов
        current_count = await cache_service.get(cache_key)
        current_count = int(current_count) if current_count else 0
        
        if current_count >= limit_requests:
            logger.warning(f"Rate limit exceeded for {client_ip} on {path}")
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail=f"Rate limit exceeded: {limit_requests} requests per {limit_timeframe} seconds",
                headers={"Retry-After": str(limit_timeframe)},
            )
        
        # Инкрементируем счётчик
        new_count = current_count + 1
        await cache_service.set(cache_key, new_count, expire=limit_timeframe)
        
        # Выполняем запрос
        response = await call_next(request)
        
        # Добавляем заголовки с информацией о лимите
        response.headers["X-RateLimit-Limit"] = str(limit_requests)
        response.headers["X-RateLimit-Remaining"] = str(max(0, limit_requests - new_count))
        response.headers["X-RateLimit-Reset"] = str(int(time.time()) + limit_timeframe)
        
        return response
```

### ✅ Критерии приёмки этапа 3:

- [ ] JWT токены генерируются корректно
- [ ] Access токен истекает через заданное время
- [ ] Refresh токен работает для обновления
- [ ] Анонимный вход работает
- [ ] Регистрация по email/паролю работает
- [ ] Вход по email/паролю работает
- [ ] Конвертация анонимного пользователя в зарегистрированного работает
- [ ] Получение текущего пользователя работает
- [ ] Обновление данных пользователя работает
- [ ] Выход (logout) отзывает токены
- [ ] Rate limiting работает корректно
- [ ] Защищённые endpoints требуют авторизации
- [ ] Тесты покрывают основные сценарии

---

## Этап 4: Core API функциональность (Неделя 4)

**Цель:** Реализовать CRUD для записей об употреблении алкоголя и истории  
**Срок:** 5-7 дней  
**Необходимые ресурсы:** 1 Senior Python Developer

### 4.1. Сервис для работы с записями

**Файл:** `app/services/record_service.py`

```python
from sqlalchemy import select, and_, func, desc
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta, timezone

from app.models.record import AlcoholRecord
from app.models.user import User
from app.schemas.record import (
    RecordCreateSchema,
    RecordUpdateSchema,
    RecordResponseSchema,
)
from app.core.exceptions import (
    RecordNotFoundException,
    DuplicateRecordException,
    ValidationException,
)
import logging

logger = logging.getLogger(__name__)


class RecordService:
    """Сервис для работы с записями об употреблении алкоголя"""
    
    @staticmethod
    async def create_record(
        db: AsyncSession,
        user_id: str,
        record_data: RecordCreateSchema,
    ) -> AlcoholRecord:
        """
        Создание новой записи.
        
        Args:
            db: Сессия базы данных
            user_id: ID пользователя
            record_data: Данные для создания записи
        
        Returns:
            Созданная запись
        
        Raises:
            DuplicateRecordException: Если запись за эту дату уже существует
        """
        # Проверяем, нет ли записи за эту дату
        date_start = record_data.date.replace(hour=0, minute=0, second=0, microsecond=0)
        date_end = date_start + timedelta(days=1)
        
        result = await db.execute(
            select(AlcoholRecord).where(
                and_(
                    AlcoholRecord.user_id == user_id,
                    AlcoholRecord.date >= date_start,
                    AlcoholRecord.date < date_end,
                )
            )
        )
        existing_record = result.scalar_one_or_none()
        
        if existing_record:
            raise DuplicateRecordException(date=record_data.date.isoformat())
        
        # Создаём запись
        record = AlcoholRecord(
            user_id=user_id,
            date=record_data.date,
            consumed=record_data.consumed,
            notes=record_data.notes,
            mood=record_data.mood.value if record_data.mood else None,
            energy_level=record_data.energy_level,
        )
        
        db.add(record)
        await db.flush()
        await db.refresh(record)
        
        # Обновляем статистику пользователя
        await RecordService._update_user_stats(db, user_id)
        
        logger.info(f"Record created: {record.id} for user {user_id}")
        return record
    
    @staticmethod
    async def get_record(
        db: AsyncSession,
        record_id: str,
        user_id: str,
    ) -> AlcoholRecord:
        """Получение записи по ID"""
        result = await db.execute(
            select(AlcoholRecord).where(
                and_(
                    AlcoholRecord.id == record_id,
                    AlcoholRecord.user_id == user_id,
                )
            )
        )
        record = result.scalar_one_or_none()
        
        if not record:
            raise RecordNotFoundException(record_id=record_id)
        
        return record
    
    @staticmethod
    async def update_record(
        db: AsyncSession,
        record_id: str,
        user_id: str,
        update_data: RecordUpdateSchema,
    ) -> AlcoholRecord:
        """Обновление записи"""
        record = await RecordService.get_record(db, record_id, user_id)
        
        # Обновляем поля
        if update_data.consumed is not None:
            record.consumed = update_data.consumed
        
        if update_data.notes is not None:
            record.notes = update_data.notes
        
        if update_data.mood is not None:
            record.mood = update_data.mood.value
        
        if update_data.energy_level is not None:
            record.energy_level = update_data.energy_level
        
        await db.flush()
        await db.refresh(record)
        
        # Обновляем статистику пользователя
        await RecordService._update_user_stats(db, user_id)
        
        logger.info(f"Record updated: {record_id}")
        return record
    
    @staticmethod
    async def delete_record(
        db: AsyncSession,
        record_id: str,
        user_id: str,
    ) -> None:
        """Удаление записи"""
        record = await RecordService.get_record(db, record_id, user_id)
        
        await db.delete(record)
        await db.flush()
        
        # Обновляем статистику пользователя
        await RecordService._update_user_stats(db, user_id)
        
        logger.info(f"Record deleted: {record_id}")
    
    @staticmethod
    async def get_user_records(
        db: AsyncSession,
        user_id: str,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        limit: int = 30,
        offset: int = 0,
    ) -> List[AlcoholRecord]:
        """
        Получение записей пользователя за период.
        
        Args:
            db: Сессия базы данных
            user_id: ID пользователя
            start_date: Начальная дата (включительно)
            end_date: Конечная дата (включительно)
            limit: Максимальное количество записей
            offset: Сдвиг для пагинации
        
        Returns:
            Список записей
        """
        query = select(AlcoholRecord).where(AlcoholRecord.user_id == user_id)
        
        # Фильтрация по дате
        if start_date:
            query = query.where(AlcoholRecord.date >= start_date)
        
        if end_date:
            query = query.where(AlcoholRecord.date <= end_date)
        
        # Сортировка и пагинация
        query = query.order_by(desc(AlcoholRecord.date)).limit(limit).offset(offset)
        
        result = await db.execute(query)
        records = result.scalars().all()
        
        return list(records)
    
    @staticmethod
    async def get_user_stats(
        db: AsyncSession,
        user_id: str,
        days: int = 30,
    ) -> Dict[str, Any]:
        """
        Получение статистики пользователя за период.
        
        Args:
            db: Сессия базы данных
            user_id: ID пользователя
            days: Количество дней для анализа
        
        Returns:
            Словарь со статистикой
        """
        end_date = datetime.now(timezone.utc)
        start_date = end_date - timedelta(days=days)
        
        # Получаем записи за период
        records = await RecordService.get_user_records(
            db, user_id, start_date, end_date, limit=365
        )
        
        # Вычисляем статистику
        total_records = len(records)
        sober_days = sum(1 for r in records if not r.consumed)
        drinking_days = sum(1 for r in records if r.consumed)
        sober_percentage = (sober_days / total_records * 100) if total_records > 0 else 0
        
        # Вычисляем серию трезвости
        streak = await RecordService._calculate_streak(records)
        
        return {
            "total_records": total_records,
            "sober_days": sober_days,
            "drinking_days": drinking_days,
            "sober_percentage": round(sober_percentage, 1),
            "current_streak": streak,
        }
    
    @staticmethod
    async def _calculate_streak(records: List[AlcoholRecord]) -> int:
        """
        Вычисление текущей серии трезвости.
        
        Args:
            records: Список записей, отсортированный по убыванию даты
        
        Returns:
            Длина текущей серии трезвости
        """
        streak = 0
        today = datetime.now(timezone.utc).date()
        
        for record in records:
            record_date = record.date.date()
            
            # Если дата записи позже сегодняшней, пропускаем
            if record_date > today:
                continue
            
            # Если есть перерыв в датах, прерываем серию
            if streak > 0:
                expected_date = today - timedelta(days=streak)
                if record_date != expected_date:
                    break
            
            # Если алкоголь не употреблялся, увеличиваем серию
            if not record.consumed:
                streak += 1
            else:
                break
        
        return streak
    
    @staticmethod
    async def _update_user_stats(db: AsyncSession, user_id: str) -> None:
        """
        Обновление статистики в модели User.
        Вызывается после создания/обновления/удаления записи.
        """
        # Получаем общую статистику
        total_records = await db.execute(
            select(func.count(AlcoholRecord.id)).where(AlcoholRecord.user_id == user_id)
        )
        total_records = total_records.scalar() or 0
        
        sober_days = await db.execute(
            select(func.count(AlcoholRecord.id)).where(
                and_(
                    AlcoholRecord.user_id == user_id,
                    AlcoholRecord.consumed == False,
                )
            )
        )
        sober_days = sober_days.scalar() or 0
        
        # Получаем записи для расчёта серий
        records = await RecordService.get_user_records(db, user_id, limit=365)
        current_streak = await RecordService._calculate_streak(records)
        
        # Обновляем пользователя
        result = await db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        
        if user:
            user.total_records = total_records
            user.sober_days_count = sober_days
            user.current_streak = current_streak
            user.longest_streak = max(user.longest_streak, current_streak)
```

### 4.2. API endpoints для записей

**Файл:** `app/api/v1/records.py`

```python
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from datetime import datetime, timedelta

from app.database import get_db
from app.api.dependencies import get_current_user
from app.services.record_service import RecordService
from app.schemas.record import (
    RecordCreateSchema,
    RecordUpdateSchema,
    RecordResponseSchema,
    RecordsListSchema,
)
from app.models.user import User
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/", response_model=RecordResponseSchema, tags=["records"])
async def create_record(
    record_data: RecordCreateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Создание новой записи об употреблении алкоголя"""
    
    record = await RecordService.create_record(db, current_user.id, record_data)
    await db.commit()
    
    return RecordResponseSchema(**record.to_dict())


@router.get("/", response_model=RecordsListSchema, tags=["records"])
async def get_records(
    start_date: Optional[datetime] = Query(None, description="Начальная дата"),
    end_date: Optional[datetime] = Query(None, description="Конечная дата"),
    limit: int = Query(30, ge=1, le=100, description="Максимальное количество записей"),
    offset: int = Query(0, ge=0, description="Сдвиг для пагинации"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Получение записей пользователя с пагинацией"""
    
    # Если даты не указаны, возвращаем за последние 30 дней
    if not start_date and not end_date:
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
    
    records = await RecordService.get_user_records(
        db, current_user.id, start_date, end_date, limit, offset
    )
    
    # Получаем статистику
    stats = await RecordService.get_user_stats(db, current_user.id)
    
    return RecordsListSchema(
        records=[RecordResponseSchema(**r.to_dict()) for r in records],
        total=len(records),
        sober_days=stats["sober_days"],
        drinking_days=stats["drinking_days"],
        current_streak=stats["current_streak"],
    )


@router.get("/stats", tags=["records"])
async def get_stats(
    days: int = Query(30, ge=1, le=365, description="Количество дней для анализа"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Получение статистики пользователя за период"""
    
    stats = await RecordService.get_user_stats(db, current_user.id, days)
    
    return stats


@router.get("/streak", tags=["records"])
async def get_streak(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Получение текущей серии трезвости"""
    
    records = await RecordService.get_user_records(db, current_user.id, limit=365)
    from app.services.record_service import RecordService
    streak = await RecordService._calculate_streak(records)
    
    return {"current_streak": streak}


@router.get("/{record_id}", response_model=RecordResponseSchema, tags=["records"])
async def get_record(
    record_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Получение записи по ID"""
    
    record = await RecordService.get_record(db, record_id, current_user.id)
    
    return RecordResponseSchema(**record.to_dict())


@router.put("/{record_id}", response_model=RecordResponseSchema, tags=["records"])
async def update_record(
    record_id: str,
    update_data: RecordUpdateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Обновление записи"""
    
    record = await RecordService.update_record(
        db, record_id, current_user.id, update_data
    )
    await db.commit()
    
    return RecordResponseSchema(**record.to_dict())


@router.delete("/{record_id}", tags=["records"])
async def delete_record(
    record_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Удаление записи"""
    
    await RecordService.delete_record(db, record_id, current_user.id)
    await db.commit()
    
    return {"message": "Record deleted successfully"}
```

### 4.3. API endpoints для пользователей

**Файл:** `app/api/v1/users.py`

```python
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.api.dependencies import get_current_user, get_registered_user
from app.services.auth_service import AuthService
from app.schemas.user import UserResponseSchema, UserUpdateSchema, UserStatsSchema
from app.models.user import User

router = APIRouter()


@router.get("/me", response_model=UserResponseSchema, tags=["users"])
async def get_me(
    current_user: User = Depends(get_current_user),
):
    """Получение информации о текущем пользователе"""
    
    return UserResponseSchema(**current_user.to_dict())


@router.put("/me", response_model=UserResponseSchema, tags=["users"])
async def update_me(
    update_data: UserUpdateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Обновление данных текущего пользователя"""
    
    user = await AuthService.update_user(db, current_user.id, update_data)
    await db.commit()
    
    return UserResponseSchema(**user.to_dict())


@router.get("/me/stats", response_model=UserStatsSchema, tags=["users"])
async def get_my_stats(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Получение статистики текущего пользователя"""
    
    from app.services.record_service import RecordService
    stats = await RecordService.get_user_stats(db, current_user.id, days)
    
    total_records = stats["total_records"]
    sober_days = stats["sober_days"]
    
    return UserStatsSchema(
        total_records=total_records,
        sober_days_count=sober_days,
        drinking_days_count=stats["drinking_days"],
        current_streak=stats["current_streak"],
        longest_streak=current_user.longest_streak,
        sober_percentage=stats["sober_percentage"],
        this_week_records=await RecordService.get_user_stats(db, current_user.id, 7),
        this_month_records=await RecordService.get_user_stats(db, current_user.id, 30),
    )


@router.post("/me/convert", response_model=UserResponseSchema, tags=["users"])
async def convert_to_registered(
    email: str,
    password: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Конвертация анонимного пользователя в зарегистрированного"""
    
    user = await AuthService.convert_anonymous_to_registered(
        db, current_user.id, email, password
    )
    await db.commit()
    
    return UserResponseSchema(**user.to_dict())
```

### ✅ Критерии приёмки этапа 4:

- [ ] Создание записи работает
- [ ] Получение списка записей с пагинацией работает
- [ ] Фильтрация по дате работает
- [ ] Обновление записи работает
- [ ] Удаление записи работает
- [ ] Статистика пользователя считается корректно
- [ ] Серия трезвости вычисляется правильно
- [ ] Обновление статистики пользователя работает
- [ ] Валидация данных работает
- [ ] Обработка дубликатов за дату работает
- [ ] API документация генерируется корректно

---

## Этап 5: Push-уведомления и фоновые задачи (Неделя 5)

**Цель:** Реализовать FCM push-уведомления, Celery для фоновых задач и APScheduler  
**Срок:** 5-7 дней  
**Необходимые ресурсы:** 1 Senior Python Developer

### 5.1. Firebase Admin SDK настройка

**Установка Firebase Admin SDK:**
```bash
pip install firebase-admin
```

**Инициализация Firebase:**

**Файл:** `app/core/firebase.py`

```python
import firebase_admin
from firebase_admin import credentials, messaging
from app.core.config import settings
import logging
import os

logger = logging.getLogger(__name__)

# Инициализация Firebase Admin SDK
firebase_app = None

def initialize_firebase():
    """Инициализация Firebase Admin SDK"""
    global firebase_app
    
    try:
        if settings.firebase_credentials_path and os.path.exists(settings.firebase_credentials_path):
            cred = credentials.Certificate(settings.firebase_credentials_path)
            firebase_app = firebase_admin.initialize_app(cred, {
                'projectId': settings.firebase_project_id,
            })
            logger.info("Firebase Admin SDK initialized successfully")
        else:
            logger.warning("Firebase credentials not found. Running without push notifications.")
    except Exception as e:
        logger.error(f"Failed to initialize Firebase: {e}")


def get_firebase_app():
    """Получение инициализированного Firebase приложения"""
    global firebase_app
    if not firebase_app:
        initialize_firebase()
    return firebase_app
```

### 5.2. Сервис push-уведомлений

**Файл:** `app/services/notification_service.py`

```python
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta, timezone
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.firebase import get_firebase_app
from app.models.user import User
from app.core.exceptions import ServiceUnavailableException
import logging

logger = logging.getLogger(__name__)


class NotificationService:
    """Сервис для отправки push-уведомлений через Firebase FCM"""
    
    @staticmethod
    async def get_user_fcm_token(db: AsyncSession, user_id: str) -> Optional[str]:
        """Получение FCM токена пользователя"""
        result = await db.execute(
            select(User.fcm_token).where(User.id == user_id)
        )
        fcm_token = result.scalar_one_or_none()
        return fcm_token
    
    @staticmethod
    async def send_notification_to_user(
        db: AsyncSession,
        user_id: str,
        title: str,
        body: str,
        data: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Отправка push-уведомления конкретному пользователю.
        
        Args:
            db: Сессия базы данных
            user_id: ID пользователя
            title: Заголовок уведомления
            body: Текст уведомления
            data: Дополнительные данные
        
        Returns:
            Dict с результатом отправки
        """
        fcm_token = await NotificationService.get_user_fcm_token(db, user_id)
        
        if not fcm_token:
            logger.warning(f"No FCM token found for user {user_id}")
            return {"success": False, "error": "No FCM token"}
        
        # Формируем сообщение
        message = messaging.Message(
            notification=messaging.Notification(
                title=title,
                body=body,
            ),
            data=data or {},
            token=fcm_token,
            android=messaging.AndroidConfig(
                priority='high',
                notification=messaging.AndroidNotification(
                    channel_id='alcolog_reminders',
                    sound='default',
                ),
            ),
            apns=messaging.APNSConfig(
                payload=messaging.APNSPayload(
                    aps=messaging.Aps(
                        sound='default',
                        badge=1,
                    ),
                ),
            ),
        )
        
        # Отправляем сообщение
        try:
            app = get_firebase_app()
            response = messaging.send(message, app=app)
            
            logger.info(f"Notification sent to user {user_id}: {response}")
            return {
                "success": True,
                "message_id": response,
            }
        except messaging.UnregisteredError:
            # Токен недействителен, удаляем его
            await NotificationService._remove_invalid_token(db, user_id)
            return {"success": False, "error": "Token unregistered"}
        except messaging.InvalidArgumentError as e:
            logger.error(f"Invalid FCM argument: {e}")
            return {"success": False, "error": str(e)}
        except Exception as e:
            logger.error(f"Failed to send notification: {e}")
            return {"success": False, "error": str(e)}
    
    @staticmethod
    async def send_bulk_notifications(
        db: AsyncSession,
        user_ids: List[str],
        title: str,
        body: str,
        data: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Массовая отправка уведомлений.
        
        Args:
            db: Сессия базы данных
            user_ids: Список ID пользователей
            title: Заголовок уведомления
            body: Текст уведомления
            data: Дополнительные данные
        
        Returns:
            Dict со статистикой отправки
        """
        # Получаем FCM токены
        result = await db.execute(
            select(User.id, User.fcm_token).where(User.id.in_(user_ids))
        )
        users_tokens = {row[0]: row[1] for row in result.all() if row[1]}
        
        if not users_tokens:
            return {"success": False, "error": "No valid tokens found"}
        
        # Формируем multicast сообщение
        tokens = list(users_tokens.values())
        message = messaging.MulticastMessage(
            notification=messaging.Notification(
                title=title,
                body=body,
            ),
            data=data or {},
            tokens=tokens,
            android=messaging.AndroidConfig(
                priority='high',
            ),
        )
        
        # Отправляем
        try:
            app = get_firebase_app()
            response = messaging.send_multicast(message, app=app)
            
            logger.info(
                f"Bulk notification sent: "
                f"{response.success_count} success, {response.failure_count} failed"
            )
            
            return {
                "success": True,
                "success_count": response.success_count,
                "failure_count": response.failure_count,
            }
        except Exception as e:
            logger.error(f"Failed to send bulk notification: {e}")
            return {"success": False, "error": str(e)}
    
    @staticmethod
    async def _remove_invalid_token(db: AsyncSession, user_id: str) -> None:
        """Удаление невалидного FCM токена"""
        result = await db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        
        if user:
            user.fcm_token = None
            user.fcm_token_updated_at = None
            logger.info(f"Removed invalid FCM token for user {user_id}")
    
    @staticmethod
    async def send_daily_reminder(db: AsyncSession, user_id: str) -> Dict[str, Any]:
        """Отправка ежедневного напоминания о пропущенной отметке"""
        
        # Проверяем, есть ли запись за сегодня
        from app.services.record_service import RecordService
        today_start = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
        today_end = today_start + timedelta(days=1)
        
        records = await RecordService.get_user_records(
            db, user_id, start_date=today_start, end_date=today_end, limit=1
        )
        
        # Если записи нет, отправляем напоминание
        if not records:
            return await NotificationService.send_notification_to_user(
                db=db,
                user_id=user_id,
                title="Не забудьте отметить сегодняшний день!",
                body="Откройте AlcoLog и запишите, употребляли ли вы сегодня алкоголь.",
                data={
                    "type": "daily_reminder",
                    "action": "open_app",
                    "screen": "record_create",
                },
            )
        
        return {"success": True, "message": "User already has a record for today"}
    
    @staticmethod
    async def send_weekly_report(db: AsyncSession, user_id: str) -> Dict[str, Any]:
        """Отправка еженедельного отчёта"""
        
        # Вычисляем дату начала недели (понедельник)
        today = datetime.now(timezone.utc)
        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=6)
        
        # Получаем статистику за неделю
        from app.services.record_service import RecordService
        stats = await RecordService.get_user_records(
            db, user_id, start_date=week_start, end_date=week_end, limit=7
        )
        
        total_days = len(stats)
        sober_days = sum(1 for r in stats if not r.consumed)
        drinking_days = total_days - sober_days
        percentage = round((sober_days / total_days * 100) if total_days > 0 else 0, 1)
        
        # Формируем сообщение
        if percentage >= 80:
            message = f"Отлично! На прошлой неделе вы были трезвы {sober_days} дней из {total_days}. Это отличный результат!"
        elif percentage >= 50:
            message = f"На прошлой неделе вы были трезвы {sober_days} дней из {total_days}. Продолжайте в том же духе!"
        else:
            message = f"На прошлой неделе вы были трезвы {sober_days} дней из {total_days}. Не сдавайтесь, каждый новый день - это шанс начать заново!"
        
        # Отправляем уведомление
        return await NotificationService.send_notification_to_user(
            db=db,
            user_id=user_id,
            title=f"Ваш отчёт за неделю",
            body=message,
            data={
                "type": "weekly_report",
                "action": "open_report",
                "week_start": week_start.isoformat(),
                "week_end": week_end.isoformat(),
            },
        )
```

### 5.3. Celery для фоновых задач

**Файл:** `app/worker.py`

```python
from celery import Celery
from app.core.config import settings

# Создаём Celery приложение
celery_app = Celery(
    "alcolog",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=["app.tasks.notifications", "app.tasks.reports"],
)

# Настройки Celery
celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 минут
    task_soft_time_limit=25 * 60,  # 25 минут
    worker_prefetch_multiplier=4,
    worker_max_tasks_per_child=1000,
)
```

**Файл:** `app/tasks/notifications.py`

```python
from app.worker import celery_app
from app.services.notification_service import NotificationService
from app.database import AsyncSessionLocal
import logging

logger = logging.getLogger(__name__)


@celery_app.task(name="send_daily_reminder")
def send_daily_reminder_task(user_id: str):
    """Фоновая задача для отправки ежедневного напоминания"""
    import asyncio
    
    async def _send():
        async with AsyncSessionLocal() as db:
            return await NotificationService.send_daily_reminder(db, user_id)
    
    return asyncio.run(_send())


@celery_app.task(name="send_weekly_report")
def send_weekly_report_task(user_id: str):
    """Фоновая задача для отправки еженедельного отчёта"""
    import asyncio
    
    async def _send():
        async with AsyncSessionLocal() as db:
            return await NotificationService.send_weekly_report(db, user_id)
    
    return asyncio.run(_send())


@celery_app.task(name="check_and_send_daily_reminders")
def check_and_send_daily_reminders_task():
    """Фоновая задача для проверки и отправки напоминаний всем пользователям"""
    import asyncio
    
    async def _check():
        from app.models.user import User
        from sqlalchemy import select
        
        async with AsyncSessionLocal() as db:
            # Получаем всех активных пользователей
            result = await db.execute(
                select(User.id, User.preferences).where(
                    User.is_active == True,
                )
            )
            users = result.all()
            
            # Отправляем напоминания пользователям с включённой опцией
            sent_count = 0
            for user_id, preferences in users:
                if preferences.get("daily_reminder_enabled", True):
                    result = await NotificationService.send_daily_reminder(db, user_id)
                    if result.get("success"):
                        sent_count += 1
            
            logger.info(f"Daily reminders sent to {sent_count} users")
            return sent_count
    
    return asyncio.run(_check())
```

### 5.4. APScheduler для планирования задач

**Файл:** `app/scheduler.py`

```python
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from app.tasks.notifications import check_and_send_daily_reminders_task
from app.tasks.reports import generate_weekly_reports_task
import logging

logger = logging.getLogger(__name__)

# Создаём планировщик
scheduler = AsyncIOScheduler()


def start_scheduler():
    """Запуск планировщика"""
    
    # Ежедневная задача отправки напоминаний (каждый день в 9:00)
    scheduler.add_job(
        check_and_send_daily_reminders_task,
        CronTrigger(hour=9, minute=0),
        id="daily_reminders",
        name="Send daily reminders",
        replace_existing=True,
    )
    
    # Еженедельная задача генерации отчётов (каждый понедельник в 10:00)
    scheduler.add_job(
        generate_weekly_reports_task,
        CronTrigger(day_of_week='mon', hour=10, minute=0),
        id="weekly_reports",
        name="Generate weekly reports",
        replace_existing=True,
    )
    
    # Очистка старых токенов в Redis (каждый час)
    scheduler.add_job(
        cleanup_expired_tokens,
        CronTrigger(minute=0),
        id="cleanup_tokens",
        name="Cleanup expired tokens",
        replace_existing=True,
    )
    
    scheduler.start()
    logger.info("Scheduler started")


async def cleanup_expired_tokens():
    """Очистка истёкших токенов в Redis"""
    from app.core.cache import cache_service
    # Реализация очистки
    pass


def shutdown_scheduler():
    """Остановка планировщика"""
    scheduler.shutdown()
    logger.info("Scheduler stopped")
```

### 5.5. API endpoints для уведомлений

**Файл:** `app/api/v1/notifications.py`

```python
from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

from app.database import get_db
from app.api.dependencies import get_current_user
from app.services.notification_service import NotificationService
from app.models.user import User

router = APIRouter()


class SendNotificationSchema(BaseModel):
    """Схема для отправки уведомления"""
    title: str
    body: str
    data: dict = {}


@router.post("/send", tags=["notifications"])
async def send_notification(
    notification_data: SendNotificationSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Отправка тестового уведомления текущему пользователю"""
    
    result = await NotificationService.send_notification_to_user(
        db=db,
        user_id=current_user.id,
        title=notification_data.title,
        body=notification_data.body,
        data=notification_data.data,
    )
    
    return result


@router.post("/test/daily-reminder", tags=["notifications"])
async def test_daily_reminder(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Отправка тестового ежедневного напоминания"""
    
    result = await NotificationService.send_daily_reminder(db, current_user.id)
    
    return result


@router.post("/test/weekly-report", tags=["notifications"])
async def test_weekly_report(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Отправка тестового еженедельного отчёта"""
    
    result = await NotificationService.send_weekly_report(db, current_user.id)
    
    return result
```

### ✅ Критерии приёмки этапа 5:

- [ ] Firebase Admin SDK инициализирован
- [ ] Отправка одиночных уведомлений работает
- [ ] Массовая отправка уведомлений работает
- [ ] Обработка невалидных токенов работает
- [ ] Celery worker запускается
- [ ] Фоновые задачи выполняются
- [ ] APScheduler запускается
- [ ] Планировщик выполняет задачи по расписанию
- [ ] Ежедневные напоминания отправляются
- [ ] Еженедельные отчёты отправляются
- [ ] Тестовые endpoints работают

---

## Этап 6: Аналитика и отчёты (Неделя 6)

**Цель:** Реализовать еженедельные отчёты, рекомендации статей и аналитику  
**Срок:** 5-7 дней  
**Необходимые ресурсы:** 1 Senior Python Developer

### 6.1. Сервис еженедельных отчётов

**Файл:** `app/services/report_service.py`

```python
from sqlalchemy import select, and_, func
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta, timezone

from app.models.report import WeeklyReport
from app.models.record import AlcoholRecord
from app.models.user import User
from app.models.article import Article
from app.core.exceptions import ValidationException
import logging

logger = logging.getLogger(__name__)


class ReportService:
    """Сервис для работы с еженедельными отчётами"""
    
    @staticmethod
    async def generate_weekly_report(
        db: AsyncSession,
        user_id: str,
        week_start: Optional[datetime] = None,
    ) -> WeeklyReport:
        """
        Генерация еженедельного отчёта.
        
        Args:
            db: Сессия базы данных
            user_id: ID пользователя
            week_start: Начало недели (если None, берётся текущая неделя)
        
        Returns:
            Созданный или обновлённый отчёт
        """
        # Вычисляем даты недели
        if not week_start:
            today = datetime.now(timezone.utc)
            week_start = today - timedelta(days=today.weekday())
        
        week_end = week_start + timedelta(days=6, hours=23, minutes=59, seconds=59)
        
        # Проверяем, существует ли отчёт за эту неделю
        result = await db.execute(
            select(WeeklyReport).where(
                and_(
                    WeeklyReport.user_id == user_id,
                    WeeklyReport.week_start == week_start,
                )
            )
        )
        existing_report = result.scalar_one_or_none()
        
        if existing_report:
            return existing_report
        
        # Получаем записи за неделю
        records_result = await db.execute(
            select(AlcoholRecord).where(
                and_(
                    AlcoholRecord.user_id == user_id,
                    AlcoholRecord.date >= week_start,
                    AlcoholRecord.date <= week_end,
                )
            ).order_by(AlcoholRecord.date)
        )
        records = records_result.scalars().all()
        
        # Вычисляем статистику
        total_days = 7
        recorded_days = len(records)
        sober_days = sum(1 for r in records if not r.consumed)
        drinking_days = sum(1 for r in records if r.consumed)
        
        # Генерируем персонализированное сообщение
        percentage = (sober_days / total_days * 100) if total_days > 0 else 0
        message_title, message_body = ReportService._generate_message(
            sober_days, total_days, percentage
        )
        
        # Подбираем рекомендуемую статью
        recommended_article = await ReportService._get_recommended_article(
            db, percentage
        )
        
        # Создаём отчёт
        report = WeeklyReport(
            user_id=user_id,
            week_start=week_start,
            week_end=week_end,
            week_number=week_start.isocalendar()[1],
            year=week_start.year,
            total_days=total_days,
            recorded_days=recorded_days,
            sober_days=sober_days,
            drinking_days=drinking_days,
            message_title=message_title,
            message_body=message_body,
            recommended_article_id=recommended_article.id if recommended_article else None,
        )
        
        db.add(report)
        await db.flush()
        await db.refresh(report)
        
        logger.info(f"Weekly report generated for user {user_id}: week {week_start.isoformat()}")
        return report
    
    @staticmethod
    def _generate_message(sober_days: int, total_days: int, percentage: float) -> tuple:
        """Генерация персонализированного сообщения"""
        
        if percentage >= 80:
            title = "Отличный результат!"
            body = (
                f"На прошлой неделе вы были трезвы {sober_days} дней из {total_days}. "
                f"Это снижает риск заболеваний печени на {int(percentage * 0.3)}%! "
                "Продолжайте в том же духе!"
            )
        elif percentage >= 50:
            title = "Хороший результат!"
            body = (
                f"На прошлой неделе вы были трезвы {sober_days} дней из {total_days}. "
                f"Каждый день без алкоголя - это победа над привычкой. "
                "Не останавливайтесь на достигнутом!"
            )
        else:
            title = "Есть куда расти!"
            body = (
                f"На прошлой неделе вы были трезвы {sober_days} дней из {total_days}. "
                "Помните, что каждый день — это новый шанс. "
                "Не сдавайтесь, вы сможете!"
            )
        
        return title, body
    
    @staticmethod
    async def _get_recommended_article(
        db: AsyncSession,
        percentage: float,
    ) -> Optional[Article]:
        """Подбор рекомендуемой статьи на основе статистики"""
        
        # Выбираем категорию статьи на основе процента
        if percentage >= 80:
            category = "health"
        elif percentage >= 50:
            category = "motivation"
        else:
            category = "education"
        
        # Получаем рекомендуемую статью
        result = await db.execute(
            select(Article).where(
                and_(
                    Article.category == category,
                    Article.is_active == True,
                )
            ).order_by(func.random()).limit(1)
        )
        article = result.scalar_one_or_none()
        
        return article
    
    @staticmethod
    async def get_user_reports(
        db: AsyncSession,
        user_id: str,
        limit: int = 10,
        offset: int = 0,
    ) -> List[WeeklyReport]:
        """Получение отчётов пользователя"""
        
        result = await db.execute(
            select(WeeklyReport)
            .where(WeeklyReport.user_id == user_id)
            .order_by(WeeklyReport.week_start.desc())
            .limit(limit)
            .offset(offset)
        )
        reports = result.scalars().all()
        
        return list(reports)
    
    @staticmethod
    async def mark_report_viewed(
        db: AsyncSession,
        report_id: str,
        user_id: str,
    ) -> WeeklyReport:
        """Отметка отчёта как просмотренного"""
        
        result = await db.execute(
            select(WeeklyReport).where(
                and_(
                    WeeklyReport.id == report_id,
                    WeeklyReport.user_id == user_id,
                )
            )
        )
        report = result.scalar_one_or_none()
        
        if not report:
            raise ValidationException(detail="Report not found")
        
        if not report.viewed:
            report.viewed = True
            report.viewed_at = datetime.now(timezone.utc)
            await db.flush()
            await db.refresh(report)
        
        return report
```

### 6.2. Сервис статей

**Файл:** `app/services/article_service.py`

```python
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.models.article import Article
from app.schemas.article import ArticleCreateSchema, ArticleUpdateSchema
import logging

logger = logging.getLogger(__name__)


class ArticleService:
    """Сервис для работы со статьями"""
    
    @staticmethod
    async def create_article(
        db: AsyncSession,
        article_data: ArticleCreateSchema,
    ) -> Article:
        """Создание новой статьи"""
        
        article = Article(
            title=article_data.title,
            content=article_data.content,
            summary=article_data.summary,
            source=article_data.source,
            source_url=article_data.source_url,
            category=article_data.category,
            tags=article_data.tags,
            is_featured=article_data.is_featured,
        )
        
        db.add(article)
        await db.flush()
        await db.refresh(article)
        
        logger.info(f"Article created: {article.id}")
        return article
    
    @staticmethod
    async def get_article(
        db: AsyncSession,
        article_id: str,
        increment_views: bool = True,
    ) -> Article:
        """Получение статьи по ID"""
        
        result = await db.execute(
            select(Article).where(Article.id == article_id)
        )
        article = result.scalar_one_or_none()
        
        if not article:
            raise ValidationException(detail="Article not found")
        
        # Инкрементируем счётчик просмотров
        if increment_views:
            article.increment_view_count()
            await db.flush()
        
        return article
    
    @staticmethod
    async def get_articles(
        db: AsyncSession,
        category: Optional[str] = None,
        is_featured: bool = False,
        is_active: bool = True,
        limit: int = 20,
        offset: int = 0,
    ) -> List[Article]:
        """Получение списка статей"""
        
        query = select(Article).where(Article.is_active == is_active)
        
        if category:
            query = query.where(Article.category == category)
        
        if is_featured:
            query = query.where(Article.is_featured == True)
        
        query = query.order_by(Article.created_at.desc()).limit(limit).offset(offset)
        
        result = await db.execute(query)
        articles = result.scalars().all()
        
        return list(articles)
    
    @staticmethod
    async def get_featured_articles(db: AsyncSession, limit: int = 5) -> List[Article]:
        """Получение рекомендуемых статей"""
        
        return await ArticleService.get_articles(
            db, is_featured=True, limit=limit
        )
    
    @staticmethod
    async def search_articles(
        db: AsyncSession,
        query: str,
        limit: int = 20,
    ) -> List[Article]:
        """Поиск статей по заголовку и содержимому"""
        
        search_pattern = f"%{query}%"
        
        result = await db.execute(
            select(Article).where(
                Article.title.ilike(search_pattern)
            )
            .order_by(Article.created_at.desc())
            .limit(limit)
        )
        articles = result.scalars().all()
        
        return list(articles)
```

### 6.3. API endpoints для отчётов

**Файл:** `app/api/v1/reports.py`

```python
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from datetime import datetime

from app.database import get_db
from app.api.dependencies import get_current_user
from app.services.report_service import ReportService
from app.schemas.report import WeeklyReportResponseSchema
from app.models.user import User

router = APIRouter()


@router.get("/", tags=["reports"])
async def get_reports(
    limit: int = Query(10, ge=1, le=50),
    offset: int = Query(0, ge=0),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Получение еженедельных отчётов пользователя"""
    
    reports = await ReportService.get_user_reports(
        db, current_user.id, limit, offset
    )
    
    return {
        "reports": [WeeklyReportResponseSchema(**r.to_dict()) for r in reports],
        "total": len(reports),
    }


@router.post("/generate", tags=["reports"])
async def generate_report(
    week_start: Optional[datetime] = Query(None, description="Начало недели (понедельник)"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Генерация еженедельного отчёта"""
    
    report = await ReportService.generate_weekly_report(
        db, current_user.id, week_start
    )
    await db.commit()
    
    return WeeklyReportResponseSchema(**report.to_dict())


@router.get("/{report_id}", tags=["reports"])
async def get_report(
    report_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Получение отчёта по ID"""
    
    # TODO: реализовать
    pass


@router.post("/{report_id}/view", tags=["reports"])
async def mark_viewed(
    report_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Отметка отчёта как просмотренного"""
    
    report = await ReportService.mark_report_viewed(db, report_id, current_user.id)
    await db.commit()
    
    return {"message": "Report marked as viewed"}
```

### 6.4. API endpoints для статей

**Файл:** `app/api/v1/articles.py`

```python
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from app.database import get_db
from app.api.dependencies import get_current_user, get_optional_user
from app.services.article_service import ArticleService
from app.schemas.article import (
    ArticleResponseSchema,
    ArticleListSchema,
    ArticleCreateSchema,
)
from app.models.user import User

router = APIRouter()


@router.get("/", response_model=ArticleListSchema, tags=["articles"])
async def get_articles(
    category: Optional[str] = Query(None, description="Категория статей"),
    featured: bool = Query(False, description="Только рекомендуемые статьи"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: AsyncSession = Depends(get_db),
):
    """Получение списка статей"""
    
    articles = await ArticleService.get_articles(
        db, category, featured, limit=limit, offset=offset
    )
    
    return ArticleListSchema(
        articles=[ArticleResponseSchema(**a.to_dict()) for a in articles],
        total=len(articles),
        page=offset // limit + 1,
        page_size=limit,
    )


@router.get("/featured", response_model=ArticleListSchema, tags=["articles"])
async def get_featured_articles(
    limit: int = Query(5, ge=1, le=10),
    db: AsyncSession = Depends(get_db),
):
    """Получение рекомендуемых статей"""
    
    articles = await ArticleService.get_featured_articles(db, limit)
    
    return ArticleListSchema(
        articles=[ArticleResponseSchema(**a.to_dict()) for a in articles],
        total=len(articles),
        page=1,
        page_size=limit,
    )


@router.get("/search", response_model=ArticleListSchema, tags=["articles"])
async def search_articles(
    q: str = Query(..., min_length=3, description="Поисковый запрос"),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    """Поиск статей"""
    
    articles = await ArticleService.search_articles(db, q, limit)
    
    return ArticleListSchema(
        articles=[ArticleResponseSchema(**a.to_dict()) for a in articles],
        total=len(articles),
        page=1,
        page_size=limit,
    )


@router.get("/{article_id}", response_model=ArticleResponseSchema, tags=["articles"])
async def get_article(
    article_id: str,
    db: AsyncSession = Depends(get_db),
):
    """Получение статьи по ID"""
    
    article = await ArticleService.get_article(db, article_id)
    await db.commit()
    
    return ArticleResponseSchema(**article.to_dict())


@router.post("/", response_model=ArticleResponseSchema, tags=["articles"])
async def create_article(
    article_data: ArticleCreateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Создание новой статьи (только для admin)"""
    
    # TODO: добавить проверку на admin права
    article = await ArticleService.create_article(db, article_data)
    await db.commit()
    
    return ArticleResponseSchema(**article.to_dict())
```

### ✅ Критерии приёмки этапа 6:

- [ ] Еженедельные отчёты генерируются корректно
- [ ] Сообщения персонализируются на основе статистики
- [ ] Рекомендуемые статьи подбираются правильно
- [ ] Отчёты сохраняются в базе данных
- [ ] Просмотр отчётов отмечается
- [ ] Статьи создаются и получаются
- [ ] Поиск статей работает
- [ ] Рекомендуемые статьи получаются
- [ ] Счётчик просмотров статей инкрементируется

---

## Этап 7: Тестирование и оптимизация (Неделя 7)

**Цель:** Написать тесты, оптимизировать производительность и подготовить к продакшену  
**Срок:** 5-7 дней  
**Необходимые ресурсы:** 1 Senior Python Developer

### 7.1. Тесты

**Файл:** `tests/conftest.py`

```python
import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.pool import StaticPool
from httpx import AsyncClient, ASGITransport

from app.database import Base
from app.main import app
from app.core.config import settings


@pytest.fixture(scope="session")
def event_loop():
    """Создание event loop для асинхронных тестов"""
    import asyncio
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
async def engine():
    """Создание тестового движка SQLite в памяти"""
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    
    # Создаём таблицы
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    yield engine
    
    # Очистка
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    
    await engine.dispose()


@pytest.fixture
async def db_session(engine):
    """Создание тестовой сессии базы данных"""
    async with AsyncSession(engine, expire_on_commit=False) as session:
        yield session
        await session.rollback()


@pytest.fixture
async def client(db_session):
    """Создание тестового клиента FastAPI"""
    
    async def override_get_db():
        yield db_session
    
    app.dependency_overrides[get_db] = override_get_db
    
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        yield ac
    
    app.dependency_overrides.clear()


@pytest.fixture
def test_user_data():
    """Тестовые данные пользователя"""
    return {
        "anonymous_id": "test_anon_123",
        "email": "test@example.com",
        "is_anonymous": False,
        "preferences": {
            "timezone": "UTC",
            "language": "ru",
        },
    }
```

**Файл:** `tests/test_auth.py`

```python
import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_register_new_user(client: AsyncClient):
    """Тест регистрации нового пользователя"""
    
    response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "newuser@example.com",
            "password": "securepassword123",
        },
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert "user" in data
    assert data["user"]["email"] == "newuser@example.com"


@pytest.mark.asyncio
async def test_login_with_email(client: AsyncClient):
    """Тест входа по email"""
    
    # Сначала регистрируем пользователя
    await client.post(
        "/api/v1/auth/register",
        json={
            "email": "login@example.com",
            "password": "password123",
        },
    )
    
    # Теперь входим
    response = await client.post(
        "/api/v1/auth/login",
        json={
            "email": "login@example.com",
            "password": "password123",
        },
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data


@pytest.mark.asyncio
async def test_login_anonymous(client: AsyncClient):
    """Тест анонимного входа"""
    
    response = await client.post(
        "/api/v1/auth/login",
        json={},  # Пустой запрос - создаём нового анонимного пользователя
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["user"]["is_anonymous"] is True
```

### 7.2. Оптимизация производительности

**Кэширование статистики:**

**Файл:** `app/services/cache_service.py`

```python
from app.core.cache import cache_service
from app.core.decorators import cached
from app.services.record_service import RecordService
from functools import lru_cache


class CachedRecordService(RecordService):
    """Обёртка вокруг RecordService с кэшированием"""
    
    @staticmethod
    @cached(expire=3600, key_prefix="user_stats")
    async def get_user_stats(db, user_id: str, days: int = 30):
        """Получение статистики с кэшированием"""
        return await RecordService.get_user_stats(db, user_id, days)
```

### 7.3. Нагрузочное тестирование

**Файл:** `tests/load_test.py`

```python
import asyncio
import time
from httpx import AsyncClient


async def make_request(client: AsyncClient, endpoint: str, token: str):
    """Выполнение одного запроса"""
    headers = {"Authorization": f"Bearer {token}"}
    response = await client.get(endpoint, headers=headers)
    return response.status_code


async def load_test(num_requests: int = 1000):
    """Нагрузочный тест API"""
    
    # Получаем токен
    async with AsyncClient(base_url="http://localhost:8000") as client:
        # Логинимся
        response = await client.post("/api/v1/auth/login", json={})
        token = response.json()["access_token"]
        
        # Выполняем запросы
        start_time = time.time()
        
        tasks = [
            make_request(client, "/api/v1/records", token)
            for _ in range(num_requests)
        ]
        
        results = await asyncio.gather(*tasks)
        
        end_time = time.time()
        
        # Статистика
        success_count = sum(1 for r in results if r == 200)
        duration = end_time - start_time
        rps = num_requests / duration
        
        print(f"Load test results:")
        print(f"  Requests: {num_requests}")
        print(f"  Successful: {success_count}")
        print(f"  Duration: {duration:.2f}s")
        print(f"  Requests/sec: {rps:.2f}")


if __name__ == "__main__":
    asyncio.run(load_test(1000))
```

### ✅ Критерии приёмки этапа 7:

- [ ] Unit тесты написаны для всех сервисов
- [ ] Integration тесты для API endpoints
- [ ] Тесты покрывают минимум 80% кода
- [ ] Нагрузочные тесты выполняются
- [ ] Бенчмарки производительности собраны
- [ ] Медленные запросы оптимизированы
- [ ] Кэширование работает
- [ ] База данных оптимизирована (индексы)

---

## Этап 8: Деплой и мониторинг (Неделя 8)

**Цель:** Подготовить к продакшену, настроить мониторинг и задеплоить  
**Срок:** 5-7 дней  
**Необходимые ресурсы:** 1 Senior Python Developer + DevOps

### 8.1. Production конфигурация

**Файл:** `.env.production`

```bash
# Database
DATABASE_URL=postgresql+asyncpg://user:password@prod-db:5432/alcolog
DATABASE_POOL_SIZE=20
DATABASE_MAX_OVERFLOW=30

# Redis
REDIS_URL=redis://prod-redis:6379/0

# Security
SECRET_KEY=<сгенерированный_через_openssl_rand_-hex_32>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Application
APP_VERSION=1.0.0
DEBUG=false
ENVIRONMENT=production
LOG_LEVEL=INFO

# CORS
CORS_ORIGINS=["https://yourapp.com","https://app.yourapp.com"]

# Firebase
FIREBASE_CREDENTIALS_PATH=/app/secrets/firebase-credentials.json
FIREBASE_PROJECT_ID=alcolog-production

# Sentry
SENTRY_DSN=https://your-sentry-dsn@sentry.io/project-id
```

### 8.2. Docker Compose для Production

**Файл:** `docker-compose.prod.yml`

```yaml
version: '3.8'

services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql+asyncpg://postgres:${POSTGRES_PASSWORD}@db:5432/alcolog
      - REDIS_URL=redis://:${REDIS_PASSWORD}@redis:6379/0
      - SECRET_KEY=${SECRET_KEY}
      - DEBUG=False
      - ENVIRONMENT=production
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_healthy
    volumes:
      - ./logs:/app/logs
    restart: always
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
    deploy:
      replicas: 2
      resources:
        limits:
          cpus: '1'
          memory: 1G
        reservations:
          cpus: '0.5'
          memory: 512M

  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_DB=alcolog
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./backups:/backups
    restart: always
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G

  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes --requirepass ${REDIS_PASSWORD}
    volumes:
      - redis_data:/data
    restart: always
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/nginx/ssl:ro
    depends_on:
      - app
    restart: always

  prometheus:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prometheus_data:/prometheus
    restart: always

  grafana:
    image: grafana/grafana
    ports:
      - "3001:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=${GRAFANA_PASSWORD}
    volumes:
      - grafana_data:/var/lib/grafana
    restart: always

volumes:
  postgres_data:
  redis_data:
  prometheus_data:
  grafana_data:
```

### 8.3. CI/CD Pipeline

**Файл:** `.github/workflows/ci-cd.yml`

```yaml
name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_PASSWORD: test_password
          POSTGRES_DB: test_db
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432
      
      redis:
        image: redis:7-alpine
        options: >-
          --health-cmd "redis-cli ping"
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 6379:6379
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Run linters
      run: |
        black --check .
        flake8 . --max-line-length=79
    
    - name: Run tests
      env:
        DATABASE_URL: postgresql://postgres:test_password@localhost:5432/test_db
        REDIS_URL: redis://localhost:6379/0
        SECRET_KEY: test_secret_key_for_ci
      run: |
        pytest --cov=app --cov-report=xml --cov-report=html
    
    - name: Upload coverage
      uses: codecov/codecov-action@v3

  build:
    needs: test
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Docker Buildx
      uses: docker/setup-buildx-action@v2
    
    - name: Build and push
      uses: docker/build-push-action@v4
      with:
        context: .
        push: true
        tags: |
          ghcr.io/${{ github.repository }}:${{ github.sha }}
          ghcr.io/${{ github.repository }}:latest
        cache-from: type=gha
        cache-to: type=gha,mode=max

  deploy:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - name: Deploy to production
      run: |
        echo "Deploying to production..."
        # Добавьте команды деплоя
```

### ✅ Критерии приёмки этапа 8:

- [ ] Production конфигурация подготовлена
- [ ] Docker образы собраны
- [ ] Docker Compose для production работает
- [ ] CI/CD pipeline настроен и работает
- [ ] Тесты проходят в CI
- [ ] Тесты проходят в CI
- [ ] Docker образы публикуются в registry
- [ ] Приложение деплоится на сервер
- [ ] Health checks работают
- [ ] Prometheus метрики собираются
- [ ] Grafana дашборды настроены
- [ ] Sentry для error tracking настроен
- [ ] Логи собираются и анализируются
- [ ] Backup базы данных настроен

---

## Чек-лист готовности MVP

### Функциональные требования

- [ ] **Аутентификация**
  - [ ] Анонимный вход
  - [ ] Регистрация по email/паролю
  - [ ] Вход по email/паролю
  - [ ] Обновление токенов (refresh)
  - [ ] Выход из системы

- [ ] **Записи об употреблении**
  - [ ] Создание записи (пил/не пил)
  - [ ] Просмотр истории за 7-30 дней
  - [ ] Редактирование записи
  - [ ] Удаление записи
  - [ ] Отметка настроения (mood, energy)

- [ ] **Статистика**
  - [ ] Количество трезвых дней
  - [ ] Текущая серия трезвости
  - [ ] Процент трезвых дней
  - [ ] Статистика за неделю/месяц

- [ ] **Push-уведомления**
  - [ ] Ежедневные напоминания
  - [ ] Еженедельные отчёты
  - [ ] Персонализированные сообщения

- [ ] **Статьи**
  - [ ] Просмотр списка статей
  - [ ] Чтение статьи
  - [ ] Рекомендуемые статьи
  - [ ] Поиск по статьям

### Технические требования

- [ ] **Производительность**
  - [ ] API отвечает менее чем за 200ms
  - [ ] 99.9% uptime
  - [ ] Поддержка 1000 concurrent users

- [ ] **Безопасность**
  - [ ] JWT аутентификация
  - [ ] Rate limiting
  - [ ] CORS настроен
  - [ ] Валидация данных

- [ ] **Мониторинг**
  - [ ] Health checks
  - [ ] Логи собираются
  - [ ] Errors отслеживаются
  - [ ] Метрики собираются

---

## Расчёт трудозатрат и ресурсов

### Команда

| Роль | Количество | Участие |
|------|------------|----------|
| Senior Python Developer | 1 | 100% (8 недель) |
| QA Engineer | 1 | 50% (4 недели) |
| DevOps Engineer | 1 | 25% (2 недели) |
| **Всего** | **2.75** | **человеко-недель** |

### Бюджет

| Категория | Стоимость |
|----------|-----------|
| Разработка | $12,000 - $18,000 |
| Инфраструктура (3 месяца) | $225 - $450 |
| Firebase (Spark plan) | $0 |
| Мониторинг (Sentry free) | $0 |
| **Итого на MVP** | **~$12,500 - $18,500** |

### Риски и митигация

| Риск | Вероятность | Влияние | Митигация |
|------|-------------|----------|------------|
| Утечка памяти | Средняя | Высокая | Profile тесты, оптимизация queries |
| DDoS атаки | Низкая | Высокая | Rate limiting, Cloudflare |
| Потеря данных | Низкая | Критическое | Бэкапы, шифрование, логирование |
| Firebase не работает | Низкая | Средняя | Резервный канал: email |

---

## Дополнительные ресурсы

### Документация

- [FastAPI Official Docs](https://fastapi.tiangolo.com/)
- [SQLAlchemy 2.0 Docs](https://docs.sqlalchemy.org/en/20/)
- [Pydantic V2 Docs](https://docs.pydantic.dev/latest/)
- [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html)

### Лучшие практики

- [FastAPI Best Practices](https://github.com/zhanymkanov/fastapi-best-practices)
- [Async Python Patterns](https://www.youtube.com/watch?v=Ph9ESsv8TUY)
- [PostgreSQL Performance](https://wiki.postgresql.org/wiki/Performance_Optimization)

### Инструменты

- **IDE**: VS Code с Python extension
- **API Testing**: Postman, Insomnia
- **DB Management**: pgAdmin, DBeaver
- **Redis Client**: RedisInsight
- **Profiling**: py-spy, scalene

---

**Конец плана разработки backend для AlcoLog** 🚀
