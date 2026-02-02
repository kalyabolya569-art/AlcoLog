# Backend Requirements for AlcoLog Application

## 1. Project Overview

**AlcoLog** - бэкенд-сервис для отслеживания употребления алкоголя с ежедневной отметкой и еженедельной аналитикой.

### Business Value
- Часть wellness-платформы и программ корпоративного здоровья
- Потенциал монетизации: премиум-отчёты, интеграция с психологом, аналитика по месяцам
- Социальная миссия - поддержка трезвости

### User Scenarios
1. Ежедневная отметка (пил/не пил)
2. Просмотр истории за последние 7-30 дней
3. Еженедельный отчёт (по понедельникам)
4. Чтение мотивационных статей
5. Мотивационные напоминания

## 2. Backend Technical Stack

### 2.1 Backend & Database

#### Primary Choice: Python + FastAPI + PostgreSQL + Uvicorn

**Архитектура стека:**
```
Python 3.11+ (язык программирования)
    ↓
FastAPI (асинхронный веб-фреймворк)
    ↓
Uvicorn (ASGI-сервер)
    ↓
SQLAlchemy 2.0 (ORM)
    ↓
asyncpg (async драйвер PostgreSQL)
    ↓
PostgreSQL 15+ (реляционная база данных)
```

**Rationale**:
- **Python 3.11+**: Современный язык с отличной поддержкой асинхронности, огромной экосистемой библиотек и высоким уровнем абстракции для быстрой разработки
- **FastAPI**: Высокопроизводительный асинхронный фреймворк на Python с автоматической документацией OpenAPI, встроенной валидацией данных и типизацией
- **PostgreSQL**: Надежная СУБД с ACID-транзакциями, JSON-поддержкой и высокой производительностью
- **Uvicorn**: Lightning-fast ASGI сервер на Python для запуска FastAPI приложений
- Полный контроль над бизнес-логикой на Python
- Асинхронная обработка запросов (async/await)
- Гибкость в расширении функциональности
- Экономическая эффективность при росте пользователей

**Core Stack**:
- **Python 3.11+**: Основной язык программирования с асинхронными возможностями (async/await)
- **FastAPI**: Современный асинхронный Python-фреймворк для REST API с автоматической документацией OpenAPI
- **Uvicorn**: Высокопроизводительный ASGI сервер на Python для запуска FastAPI приложений
- **PostgreSQL 15+**: Реляционная база данных с ACID-транзакциями и высокой производительностью
- **SQLAlchemy 2.0**: Python ORM с асинхронной поддержкой для работы с базой данных
- **asyncpg**: Асинхронный Python драйвер для PostgreSQL с высокой производительностью
- **Pydantic 2**: Python библиотека для валидации данных и сериализации с автогенерацией схем
- **Redis**: Кэширование, сессии и очередь для фоновых задач
- **Alembic**: Python инструмент для управления миграциями базы данных

**Key Dependencies**:
```python
# requirements.txt
# Core Framework
fastapi==0.115.0
uvicorn[standard]==0.30.0
python-multipart==0.0.7

# Database & ORM
sqlalchemy==2.0.36
asyncpg==0.29.0  # Для async PostgreSQL
alembic==1.13.1
redis==5.2.0

# Security & Authentication
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
pydantic-settings==2.4.0
authlib==1.3.2

# Data Validation
pydantic==2.8.0

# HTTP Client
httpx==0.27.0

# Background Tasks
celery==5.4.0
apscheduler==3.10.4

# Development & Testing
pytest==8.3.0
pytest-asyncio==0.23.0
pytest-cov==5.0.0
black==24.8.0
flake8==7.1.0
mypy==1.11.0
```

**Middleware Stack**:
- **CORS**: Обработка кросс-доменных запросов
- **GZip**: Сжатие ответов для улучшения производительности
- **Rate Limiting**: Ограничение количества запросов
- **JWT Middleware**: Обработка JWT токенов
- **Logging**: Централизованное логирование
- **Tracing**: Распределенное трассирование (опционально)

**Alternative: Supabase + FastAPI (Python)**
**Rationale**:
- Open-source альтернатива Firebase
- PostgreSQL database как основа
- Real-time subscriptions через WebSockets
- Встроенная аутентификация
- Storage для файлов
- Интеграция с FastAPI через Python клиентские библиотеки

**Stack**:
- `python: 3.11+` (основной язык)
- `fastapi: ^0.104.0` (Python фреймворк)
- `supabase: ^1.0.0` (Python клиент)
- `postgresql: ^15.0` (база данных)
- `redis: ^5.0.0` (кэширование)

### 2.2 Database Schema

#### Migration Setup
```python
# alembic.ini
[alembic]
script_location = migrations
sqlalchemy.url = postgresql+asyncpg://user:password@localhost:5432/alcolog

[post_write_hooks]
hooks = black
black.type = console_scripts
black.entrypoint = black
black.options = -l 79
black.files = %(relpath)migrations/versions/*.py
```

```python
# migrations/env.py
from alembic import context
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from app.database import Base
from app.models.user import User
from app.models.record import AlcoholRecord
from app.models.article import Article
from app.models.report import WeeklyReport

config = context.config

target_metadata = Base.metadata

def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )
        with context.begin_transaction():
            context.run_migrations()
```

#### Users Table
```python
from sqlalchemy import Column, String, DateTime, JSON, Boolean, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True)
    anonymous_id = Column(String, unique=True, index=True)
    email = Column(String, nullable=True, unique=True)
    is_anonymous = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # FCM токен для push-уведомлений
    fcm_token = Column(String, nullable=True, index=True)

    # Настройки пользователя
    preferences = Column(JSON, default={
        "timezone": "UTC",
        "notification_time": "09:00",
        "language": "ru"
    })

    # Статистика
    total_records = Column(Integer, default=0)
    sober_days_count = Column(Integer, default=0)

    # Методы
    def to_dict(self):
        return {
            "id": self.id,
            "anonymousId": self.anonymous_id,
            "email": self.email,
            "createdAt": self.created_at.isoformat(),
            "preferences": self.preferences
        }
```

#### AlcoholRecords Table
```python
from sqlalchemy import Index
from sqlalchemy.orm import selectinload
from sqlalchemy import select, func, and_

class AlcoholRecord(Base):
    __tablename__ = "alcohol_records"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    date = Column(DateTime(timezone=True), nullable=False, index=True)
    consumed = Column(Boolean, nullable=False)  # true = пил алкоголь, false = не пил
    notes = Column(String, nullable=True)  # Дополнительные заметки
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Композитные индексы для производительности
    __table_args__ = (
        Index('idx_user_date', 'user_id', 'date'),  # Основной индекс для запросов по периоду
        Index('idx_user_consumed', 'user_id', 'consumed'),  # Для фильтрации по статусу употребления
        Index('idx_date_consumed', 'date', 'consumed'),  # Для агрегированной статистики
    )
    
    # Оптимизированные методы запросов
    @classmethod
    async def get_user_stats(cls, session, user_id: str, days: int = 30):
        """Получение статистики пользователя за последние N дней"""
        from datetime import datetime, timedelta
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        result = await session.execute(
            select(cls)
            .where(cls.user_id == user_id)
            .where(cls.date >= start_date)
            .where(cls.date <= end_date)
            .order_by(cls.date.desc())
        )
        return result.scalars().all()
    
    @classmethod
    async def get_streak(cls, session, user_id: str):
        """Получение текущей серии трезвости (оптимизировано)"""
        from datetime import datetime, timedelta, date

        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=365)  # Проверяем год назад

        # Получаем записи, начиная с последней и двигаясь назад
        result = await session.execute(
            select(cls.date, cls.consumed)
            .where(cls.user_id == user_id)
            .where(cls.date >= start_date)
            .where(cls.date <= end_date)
            .order_by(cls.date.desc())
        )
        records = result.all()

        # Вычисляем серию трезвости (подряд идущие дни без алкоголя)
        streak = 0
        expected_date = end_date

        for record_date, consumed in records:
            if record_date.date() == expected_date or record_date.date() == expected_date - timedelta(days=1):
                if not consumed:
                    streak += 1
                    expected_date = record_date.date()
                    # Проверяем предыдущий день
                    expected_date -= timedelta(days=1)
                else:
                    break
            else:
                break

        return streak
    
    def to_dict(self):
        return {
            "id": self.id,
            "userId": self.user_id,
            "date": self.date.isoformat(),
            "consumed": self.consumed,
            "createdAt": self.created_at.isoformat(),
            "updatedAt": self.updated_at.isoformat()
        }
```

#### Articles Table
```python
from sqlalchemy import Column, String, DateTime, JSON, Boolean, Integer, Text
from sqlalchemy.sql import func

class Article(Base):
    __tablename__ = "articles"

    id = Column(String, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    content = Column(Text, nullable=False)
    source = Column(String(200), nullable=False)  # WHO, Минздрав, научные обзоры
    url = Column(String(1000), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Категории и теги
    category = Column(String(100), default="general")
    tags = Column(JSON, default=list)

    # Метрики
    view_count = Column(Integer, default=0)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "source": self.source,
            "url": self.url,
            "isActive": self.is_active,
            "createdAt": self.created_at.isoformat(),
            "category": self.category,
            "tags": self.tags
        }
```

#### WeeklyReports Table
```python
from sqlalchemy import Column, String, DateTime, Boolean, Integer, Float, Index

class WeeklyReport(Base):
    __tablename__ = "weekly_reports"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    week_start = Column(DateTime(timezone=True), nullable=False)
    week_end = Column(DateTime(timezone=True), nullable=False)
    sober_days = Column(Integer, nullable=False)
    total_days = Column(Integer, nullable=False)
    sent = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    sent_at = Column(DateTime(timezone=True), nullable=True)

    # Индексы
    __table_args__ = (
        Index('idx_user_week', 'user_id', 'week_start'),
        Index('idx_week_sent', 'week_start', 'sent'),  # для запросов еженедельных отчётов
    )

    @property
    def percentage(self) -> float:
        """Вычисление процента трезвых дней"""
        return round((self.sober_days / self.total_days * 100), 1) if self.total_days > 0 else 0.0

    def to_dict(self):
        return {
            "id": self.id,
            "userId": self.user_id,
            "weekStart": self.week_start.isoformat(),
            "weekEnd": self.week_end.isoformat(),
            "soberDays": self.sober_days,
            "totalDays": self.total_days,
            "sent": self.sent,
            "createdAt": self.created_at.isoformat(),
            "percentage": self.percentage
        }
```

### 2.3 Push Notifications

#### Firebase Cloud Messaging Integration
**Rationale**: Сохраняем FCM как надежный и проверенный сервис push-уведомлений, интегрируя его с FastAPI.

**Implementation**:
- **FastAPI Firebase Admin SDK**: Интеграция FCM через Python библиотеку
- **Background Tasks**: Асинхронная отправка уведомлений через Celery
- **Scheduled Jobs**: Еженедельные отчёты по понедельникам через APScheduler
- **Real-time Processing**: Обработка уведомлений в реальном времени

**FCM Services**:
- **Daily Reminders**: Напоминания о пропущенных отметках
- **Weekly Reports**: Автоматические еженедельные отчёты
- **Motivational Messages**: Персонализированные сообщения на основе статистики
- **System Notifications**: Важные обновления и уведомления

**Notification Types**:
1. **Daily Reminder**: "Не забудьте отметить сегодняшний день!"
2. **Weekly Report**: "На прошлой неделе вы были трезвы 6 дней из 7. Это отличный результат!"
3. **Motivational**: Персонализированные сообщения на основе статистики
4. **Achievement**: Уведомления о достижениях (например, "30 дней трезвости!")

**FastAPI Integration**:
```python
# app/services/notification_service.py
from typing import Dict, Any, Optional
from firebase_admin import messaging
from fastapi import BackgroundTasks, HTTPException
from app.database import get_async_session
from app.models.user import User

class NotificationService:
    @staticmethod
    async def get_user_fcm_token(user_id: str) -> Optional[str]:
        """Получение FCM токена пользователя из базы данных"""
        async with get_async_session() as session:
            result = await session.execute(
                select(User).where(User.id == user_id)
            )
            user = result.scalar_one_or_none()
            return getattr(user, 'fcm_token', None)

    @staticmethod
    async def send_push_notification(user_id: str, title: str, body: str, data: Optional[Dict[str, Any]] = None):
        """Асинхронная отправка push-уведомления пользователю"""
        fcm_token = await NotificationService.get_user_fcm_token(user_id)
        
        if not fcm_token:
            return {"success": False, "error": "FCM token not found"}
        
        message = messaging.Message(
            notification=messaging.Notification(
                title=title,
                body=body
            ),
            token=fcm_token,
            data=data or {
                "type": "reminder",
                "action": "open_app"
            }
        )
        
        try:
            response = messaging.send(message)
            return {"success": True, "message_id": response.message_id}
        except messaging.UnregisteredError:
            # Удалить токен, если устройство отписалось
            await NotificationService.remove_invalid_token(user_id)
            return {"success": False, "error": "Token unregistered"}
        except messaging.InvalidArgumentError as e:
            return {"success": False, "error": f"Invalid argument: {str(e)}"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    @staticmethod
    async def remove_invalid_token(user_id: str):
        """Удаление невалидного FCM токена из базы данных"""
        async with get_async_session() as session:
            result = await session.execute(
                select(User).where(User.id == user_id)
            )
            user = result.scalar_one_or_none()
            if user:
                user.fcm_token = None
                await session.commit()

    @staticmethod
    async def send_batch_notifications(user_ids: list, title: str, body: str, data: Optional[Dict[str, Any]] = None):
        """Отправка уведомлений нескольким пользователям"""
        tokens = []
        for user_id in user_ids:
            token = await NotificationService.get_user_fcm_token(user_id)
            if token:
                tokens.append(token)
        
        if not tokens:
            return {"success": False, "error": "No valid tokens found"}
        
        multicast_message = messaging.MulticastMessage(
            notification=messaging.Notification(title=title, body=body),
            tokens=tokens,
            data=data or {}
        )
        
        try:
            response = messaging.send_multicast(multicast_message)
            return {
                "success": True,
                "success_count": response.success_count,
                "failure_count": response.failure_count
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

# app/api/notifications.py
from fastapi import APIRouter, BackgroundTasks, Depends
from app.services.notification_service import NotificationService
from app.core.security import get_current_active_user

router = APIRouter(prefix="/notifications", tags=["notifications"])

@router.post("/send")
async def send_notification(
    user_id: str,
    title: str,
    body: str,
    data: Optional[Dict[str, Any]] = None,
    current_user = Depends(get_current_active_user)
):
    """Отправка push-уведомления конкретному пользователю"""
    result = await NotificationService.send_push_notification(user_id, title, body, data)
    return result

@router.post("/send-batch")
async def send_batch_notification(
    user_ids: list,
    title: str,
    body: str,
    data: Optional[Dict[str, Any]] = None,
    current_user = Depends(get_current_active_user)
):
    """Отправка уведомлений нескольким пользователям"""
    result = await NotificationService.send_batch_notifications(user_ids, title, body, data)
    return result
```

### 2.4 Security & Privacy

#### Data Protection
- Шифрование данных в покое (AES-256)
- Шифрование при передаче (TLS 1.3)
- Анонимный вход по умолчанию
- Pseudonymization пользовательских данных

#### Compliance
- GDPR compliance
- CCPA compliance
- Локальное хранение данных (опционально)
- Экспорт данных пользователя

#### Authentication & Authorization

##### JWT Implementation
```python
# app/core/security.py
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT Scheme
security = HTTPBearer()

# ВНИМАНИЕ: SECRET_KEY должен загружаться из переменных окружения!
# Используйте openssl rand -hex 32 для генерации безопасного ключа
SECRET_KEY = "your-secret-key-here"  # Will be loaded from environment via Settings
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

class TokenData(BaseModel):
    user_id: str
    email: Optional[str] = None
    token_type: str = "access"

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire, "type": "access"})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def create_refresh_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=7)  # Refresh токен на 7 дней
    to_encode.update({"exp": expire, "type": "refresh"})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str, token_type: str = "access") -> TokenData:
    """Проверка и декодирование JWT токена"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if payload.get("type") != token_type:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Invalid token type. Expected {token_type}"
            )
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload"
            )
        return TokenData(user_id=user_id, email=payload.get("email"))
    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Could not validate credentials: {str(e)}",
            headers={"WWW-Authenticate": "Bearer"},
        )

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> TokenData:
    """Dependency для получения текущего пользователя из JWT токена"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        token_data = verify_token(credentials.credentials, "access")
        return token_data
    except JWTError:
        raise credentials_exception

async def get_current_active_user(current_user: TokenData = Depends(get_current_user)) -> TokenData:
    """Dependency для проверки активного пользователя (можно расширить)"""
    # Здесь можно добавить дополнительные проверки
    # Например: проверку ban статуса, активации аккаунта и т.д.
    return current_user
```

##### JWT Middleware
```python
# app/middleware/jwt_middleware.py
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from jose import jwt, JWTError
from app.core.security import SECRET_KEY, ALGORITHM

class JWTMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Skip JWT validation for public endpoints
        public_paths = ["/auth/login", "/auth/register", "/docs", "/redoc", "/openapi.json"]
        
        if request.url.path not in public_paths:
            authorization: str = request.headers.get("Authorization")
            if not authorization or not authorization.startswith("Bearer "):
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Not authenticated",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            
            token = authorization.split(" ")[1]
            try:
                payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
                user_id = payload.get("sub")
                if user_id is None:
                    raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        detail="Invalid token",
                        headers={"WWW-Authenticate": "Bearer"},
                    )
                
                # Add user info to request state
                request.state.current_user_id = user_id
            except JWTError:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid token",
                    headers={"WWW-Authenticate": "Bearer"},
                )
        
        response = await call_next(request)
        return response
```

##### Rate Limiting Middleware
```python
# app/middleware/rate_limit.py
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from app.core.cache import cache_service

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, requests_per_minute: int = 60):
        super().__init__(app)
        self.requests_per_minute = requests_per_minute
    
    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host
        cache_key = f"rate_limit:{client_ip}:{request.url.path}"
        
        # Проверяем количество запросов из кэша
        current_count = await cache_service.get(cache_key)
        
        if current_count and int(current_count) >= self.requests_per_minute:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded"
            )
        
        # Увеличиваем счётчик
        new_count = (int(current_count) + 1) if current_count else 1
        await cache_service.set(cache_key, new_count, expire=60)
        
        response = await call_next(request)
        return response
```

#### Authentication
- Анонимный вход (без email)
- Email/пароль (опционально)
- OAuth (Google, Apple - опционально)
- Session management
- JWT токены с refresh механизмом
- Права доступа на уровне API endpoint'ов

### 2.5 Integrations

#### Calendar Integration
- **iOS Calendar API**: Интеграция с календарем iOS через REST API
- **Android Calendar API**: Интеграция с календарем Android через REST API
- **Permission Management**: Запрос и управление разрешениями на доступ к календарю
- **Calendar Sync**: Синхронизация отметок с календарем пользователя
- **REST API Endpoints**: Пользовательские эндпоинты для работы с календарем

#### External APIs
- **Health APIs**: Интеграция с Apple HealthKit, Google Fit через REST API
- **Content APIs**: Получение статей из доверенных источников (REST API)
- **Analytics APIs**: Собственная аналитика на базе Python + PostgreSQL
- **Email Services**: Отправка отчетов через SendGrid или AWS SES
- **File Storage**: AWS S3 или Google Cloud Storage для статических файлов

#### Python Integration Stack
```python
# Пример интеграции с внешними API
import httpx
from typing import Optional, Dict, Any

class ExternalAPIService:
    def __init__(self):
        self.client = httpx.AsyncClient(timeout=30.0)
    
    async def get_health_data(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Интеграция с HealthKit/Google Fit"""
        try:
            response = await self.client.get(
                f"/api/health/{user_id}",
                headers={"Authorization": f"Bearer {self.get_token()}"}
            )
            return response.json()
        except Exception as e:
            logger.error(f"Health API error: {e}")
            return None
    
    async def fetch_articles(self, source: str) -> list:
        """Получение статей из внешних источников"""
        try:
            response = await self.client.get(
                f"/api/articles/source/{source}",
                timeout=10.0
            )
            return response.json().get("articles", [])
        except Exception as e:
            logger.error(f"Articles API error: {e}")
            return []
```

### 2.6 Performance & Scalability

#### Performance Optimization
- Lazy loading для статей
- Кэширование изображений и контента
- Offline-first подход
- Оптимизация запросов к базе данных

#### Scalability
- **FastAPI Auto-scaling**: Горизонтальное масштабирование через Kubernetes/Docker
- **PostgreSQL Replication**: Репликация для чтения и отказоустойчивости
- **Redis Cache**: Кэширование для снижения нагрузки на базу данных
- **Load Balancing**: Распределение нагрузки между экземплярами Uvicorn
- **Connection Pooling**: Оптимизация соединений с базой данных

#### Performance Optimization
- **Async Processing**: Асинхронная обработка запросов FastAPI
- **Database Indexes**: Оптимизированные индексы для частых запросов
- **Query Optimization**: Оптимизация SQL запросов
- **Response Caching**: Кэширование ответов API
- **Background Tasks**: Асинхронная обработка через Celery

#### FastAPI Performance Optimization

##### Caching Implementation
```python
# app/core/cache.py
import json
import logging
from typing import Any, Optional
from redis.asyncio import Redis
from redis.exceptions import RedisError
from app.core.config import settings

logger = logging.getLogger(__name__)

class CacheService:
    def __init__(self):
        self.redis = Redis.from_url(settings.REDIS_URL, decode_responses=True)

    async def get(self, key: str) -> Optional[Any]:
        """Получение данных из кэша с обработкой ошибок"""
        try:
            data = await self.redis.get(key)
            if data:
                return json.loads(data)
            return None
        except RedisError as e:
            logger.error(f"Redis GET error: {e}")
            return None

    async def set(self, key: str, value: Any, expire: int = 3600) -> bool:
        """Сохранение данных в кэш с обработкой ошибок"""
        try:
            await self.redis.setex(key, expire, json.dumps(value))
            return True
        except RedisError as e:
            logger.error(f"Redis SET error: {e}")
            return False

    async def delete(self, key: str) -> bool:
        """Удаление данных из кэша с обработкой ошибок"""
        try:
            return await self.redis.delete(key) == 1
        except RedisError as e:
            logger.error(f"Redis DELETE error: {e}")
            return False

    async def exists(self, key: str) -> bool:
        """Проверка существования ключа"""
        try:
            return await self.redis.exists(key) == 1
        except RedisError as e:
            logger.error(f"Redis EXISTS error: {e}")
            return False

    async def increment(self, key: str, amount: int = 1) -> int:
        """Инкремент счётчика"""
        try:
            return await self.redis.incrby(key, amount)
        except RedisError as e:
            logger.error(f"Redis INCR error: {e}")
            return 0

# Глобальный экземпляр сервиса кэширования
cache_service = CacheService()

# app/core/decorators.py
from functools import wraps
from typing import Callable
from hashlib import md5
import pickle

def cached(expire: int = 3600, key_prefix: str = ""):
    """Декоратор для кэширования результатов функций с улучшенной генерацией ключа"""
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Формируем уникальный ключ кэша
            key_data = f"{func.__name__}:{key_prefix}:{str(args)}:{str(sorted(kwargs.items()))}"
            cache_key = f"cache:{md5(key_data.encode()).hexdigest()}"

            # Проверяем наличие в кэше
            cached_result = await cache_service.get(cache_key)
            if cached_result is not None:
                return cached_result

            # Выполняем функцию и сохраняем результат в кэш
            result = await func(*args, **kwargs)
            await cache_service.set(cache_key, result, expire)
            return result
        return wrapper
    return decorator
```

##### Database Connection Pooling
```python
# app/database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from app.core.config import settings

# Создание асинхронного движка с оптимизированными параметрами пула
engine = create_async_engine(
    settings.DATABASE_URL,
    pool_size=20,  # Размер пула соединений
    max_overflow=30,  # Максимальное количество дополнительных соединений
    pool_pre_ping=True,  # Проверка соединения перед использованием
    pool_recycle=3600,  # Пересоздание соединений каждые 3600 секунд
    echo=False  # Логирование SQL запросов (отключено для продакшена)
)

# Асинхронная фабрика сессий
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def get_async_session():
    async with AsyncSessionLocal() as session:
        yield session
```

##### Response Compression
```python
# app/main.py
from fastapi import FastAPI
from starlette.middleware.gzip import GZipMiddleware

app = FastAPI(
    title="AlcoLog API",
    description="API для отслеживания употребления алкоголя",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Добавление GZip сжатия для уменьшения размера ответов
app.add_middleware(
    GZipMiddleware,
    minimum_size=1000,  # Сжимать только ответы больше 1000 байт
    compresslevel=5  # Баланс между скоростью и степенью сжатия
)
```

##### Optimized Query Examples
```python
# app/services/record_service.py
from sqlalchemy import select, func, and_
from sqlalchemy.orm import selectinload
from app.models.record import AlcoholRecord
from app.models.user import User

class RecordService:
    @staticmethod
    async def get_user_records_optimized(session, user_id: str, start_date, end_date):
        """Оптимизированный запрос для получения записей пользователя за период"""
        stmt = select(AlcoholRecord).where(
            and_(
                AlcoholRecord.user_id == user_id,
                AlcoholRecord.date >= start_date,
                AlcoholRecord.date <= end_date
            )
        ).order_by(AlcoholRecord.date.desc())
        
        result = await session.execute(stmt)
        return result.scalars().all()
    
    @staticmethod
    async def get_user_stats_aggregated(session, user_id: str, days: int = 30):
        """Агрегированные статистические данные пользователя за период"""
        from datetime import datetime, timedelta
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        # Агрегированный запрос для получения статистики
        stmt = select(
            func.count(AlcoholRecord.id).label('total_records'),
            func.sum(func.cast(AlcoholRecord.consumed, 'int')).label('drinking_days'),
            func.count(AlcoholRecord.id) - func.sum(func.cast(AlcoholRecord.consumed, 'int')).label('sober_days'),
            func.avg(func.cast(AlcoholRecord.consumed, 'int')).label('avg_drinking_ratio')
        ).where(
            and_(
                AlcoholRecord.user_id == user_id,
                AlcoholRecord.date >= start_date,
                AlcoholRecord.date <= end_date
            )
        )
        
        result = await session.execute(stmt)
        return result.first()
```

#### Uvicorn Configuration for Performance
```bash
# Production configuration
uvicorn app.main:app \
    --host 0.0.0.0 \
    --port 8000 \
    --workers 4 \
    --worker-class uvicorn.workers.UvicornWorker \
    --timeout-keep-alive 30 \
    --max-keepalive-connections 100 \
    --backlog 2048 \
    --log-level info
```

### 2.7 Development & Deployment

#### Development Environment
- **Language**: Python 3.11+
- **IDE**: VS Code, PyCharm
- **Package Manager**: pip, poetry
- **Virtual Environment**: venv, conda
- **Testing**: pytest, pytest-asyncio, FastAPI TestClient
- **Linting**: black, flake8, mypy
- **CI/CD**: GitHub Actions, GitLab CI

#### Backend Deployment
- **Runtime**: Python 3.11+
- **Application**: FastAPI (Python) + Uvicorn (ASGI server)
- **Containerization**: Docker + Docker Compose
- **Orchestration**: Kubernetes (для продакшена)
- **Database**: PostgreSQL 15+ + pgAdmin
- **Cache**: Redis + Redis Commander
- **Monitoring**: Prometheus + Grafana

#### Docker Configuration

##### Dockerfile
```dockerfile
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

# Запуск приложения
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

##### Docker Compose
```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql+asyncpg://postgres:password@db:5432/alcolog
      - REDIS_URL=redis://redis:6379
      - SECRET_KEY=${SECRET_KEY}
      - DEBUG=${DEBUG:-False}
    depends_on:
      - db
      - redis
    volumes:
      - ./app:/app/app
      - ./logs:/app/logs
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=alcolog
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init-db.sql:/docker-entrypoint-initdb.d/init.sql
    ports:
      - "5432:5432"
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped
    command: redis-server --appendonly yes

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - app
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
```

#### CI/CD Pipeline Configuration

##### GitHub Actions Workflow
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
          POSTGRES_PASSWORD: password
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
        pip install pytest pytest-cov pytest-asyncio
    
    - name: Run linters
      run: |
        black --check .
        flake8 .
        mypy .
    
    - name: Run tests
      env:
        DATABASE_URL: postgresql://postgres:password@localhost:5432/test_db
        REDIS_URL: redis://localhost:6379
        SECRET_KEY: test_secret_key
      run: |
        pytest --cov=app --cov-report=xml --cov-report=html
    
    - name: Upload coverage reports
      uses: codecov/codecov-action@v3

  build-and-push:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - name: Checkout
      uses: actions/checkout@v3
    
    - name: Set up Docker Buildx
      uses: docker/setup-buildx-action@v2
    
    - name: Login to Container Registry
      uses: docker/login-action@v2
      with:
        registry: ghcr.io
        username: ${{ github.actor }}
        password: ${{ secrets.GITHUB_TOKEN }}
    
    - name: Build and push
      uses: docker/build-push-action@v4
      with:
        context: .
        platforms: linux/amd64,linux/arm64
        push: true
        tags: |
          ghcr.io/${{ github.repository }}:${{ github.sha }}
          ghcr.io/${{ github.repository }}:latest
        cache-from: type=gha
        cache-to: type=gha,mode=max

  deploy:
    needs: build-and-push
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - name: Deploy to production
      run: |
        echo "Deploying to production..."
        # Add deployment commands here
```

#### Frontend Deployment
- **Android**: Google Play Store
- **iOS**: Apple App Store
- **Web**: PWA версия (опционально)
- **API Gateway**: Nginx + SSL termination

#### Infrastructure
- **Cloud Provider**: AWS, Google Cloud, Azure
- **Database Service**: RDS (AWS), Cloud SQL (GCP)
- **Container Registry**: ECR (AWS), Container Registry (GCP)
- **CDN**: CloudFront (AWS), Cloud CDN (GCP)

### 2.8 Monitoring & Analytics

#### Application Monitoring
- **Error Tracking**: Sentry, Rollbar
- **Performance Monitoring**: Prometheus + Grafana
- **Application Logging**: ELK Stack (Elasticsearch, Logstash, Kibana)
- **Health Checks**: FastAPI health endpoints
- **APM**: New Relic, Datadog (опционально)

#### Prometheus Integration
```python
# app/core/metrics.py
from prometheus_client import Counter, Histogram, Gauge, generate_latest
from fastapi import Request, Response
from time import time
from app.core.config import settings
from sqlalchemy import text

# Метрики для мониторинга приложения
REQUEST_COUNT = Counter(
    'http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status_code']
)

REQUEST_DURATION = Histogram(
    'http_request_duration_seconds',
    'HTTP request duration in seconds',
    ['method', 'endpoint']
)

ACTIVE_USERS = Gauge(
    'active_users',
    'Number of active users'
)

DB_CONNECTIONS = Gauge(
    'database_connections',
    'Number of database connections',
    ['pool']
)

# Список эндпоинтов, которые не стоит отслеживать
IGNORED_ENDPOINTS = ['/health', '/metrics', '/docs', '/redoc']

def should_track_endpoint(endpoint: str) -> bool:
    """Проверяет, нужно ли отслеживать метрики для данного эндпоинта"""
    for ignored in IGNORED_ENDPOINTS:
        if endpoint.startswith(ignored):
            return False
    return True

async def metrics_middleware(request: Request, call_next):
    """Промежуточное ПО для сбора метрик"""
    start_time = time()
    
    response = await call_next(request)
    
    if should_track_endpoint(request.url.path):
        # Обновляем счетчики запросов
        REQUEST_COUNT.labels(
            method=request.method,
            endpoint=request.url.path,
            status_code=response.status_code
        ).inc()
        
        # Обновляем гистограмму длительности
        duration = time() - start_time
        REQUEST_DURATION.labels(
            method=request.method,
            endpoint=request.url.path
        ).observe(duration)
    
    return response

# app/api/monitoring.py
from fastapi import APIRouter
from fastapi.responses import Response

router = APIRouter(tags=["monitoring"])

@router.get("/health")
async def health_check():
    """Проверка состояния приложения"""
    # Здесь можно добавить проверки подключения к базе данных, Redis и т.д.
    return {"status": "healthy"}

@router.get("/metrics")
async def metrics():
    """Эндпоинт для сбора метрик Prometheus"""
    return Response(generate_latest(), media_type="text/plain")
```

#### Application Logging
```python
# app/core/logging.py
import logging
import sys
from pythonjsonlogger import jsonlogger
from app.core.config import settings

class CustomJsonFormatter(jsonlogger.JsonFormatter):
    def add_fields(self, log_record, record, message_dict):
        super(CustomJsonFormatter, self).add_fields(log_record, record, message_dict)
        log_record['service'] = 'alcolog-api'
        log_record['version'] = settings.APP_VERSION
        log_record['level'] = record.levelname

def setup_logging():
    """Настройка логирования приложения"""
    log_handler = logging.StreamHandler(sys.stdout)
    formatter = CustomJsonFormatter(
        '%(asctime)s %(levelname)s %(name)s %(message)s'
    )
    log_handler.setFormatter(formatter)
    
    root_logger = logging.getLogger()
    root_logger.addHandler(log_handler)
    root_logger.setLevel(logging.INFO)
    
    # Установка уровня логирования для сторонних библиотек
    logging.getLogger("uvicorn").setLevel(logging.WARNING)
    logging.getLogger("sqlalchemy").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)

# app/main.py
from app.core.logging import setup_logging
setup_logging()
```

#### User Analytics
- **Custom Analytics**: Python-based analytics pipeline
- **Event Tracking**: Segment, Amplitude (опционально)
- **Database Analytics**: PostgreSQL analytics queries
- **Real-time Monitoring**: WebSocket connections for live stats
- **Custom Dashboards**: Grafana dashboards for business metrics

#### Python Monitoring Stack
```python
# Пример мониторинга с FastAPI
from fastapi import FastAPI
from prometheus_client import Counter, Histogram, generate_latest
import time

app = FastAPI()

# Метрики Prometheus
REQUEST_COUNT = Counter('requests_total', 'Total requests')
REQUEST_DURATION = Histogram('request_duration_seconds', 'Request duration')

@app.middleware("http")
async def metrics_middleware(request, call_next):
    REQUEST_COUNT.inc()
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    REQUEST_DURATION.observe(duration)
    return response

@app.get("/metrics")
async def metrics():
    return generate_latest()
```

### 2.9 Best Practices for FastAPI Applications

#### Project Structure
```
alcolog-backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── dependencies.py      # Shared dependencies
│   ├── core/                # Core functionality
│   │   ├── __init__.py
│   │   ├── security.py      # JWT handling
│   │   ├── config.py        # Configuration
│   │   ├── logging.py       # Logging setup
│   │   ├── metrics.py       # Prometheus metrics
│   │   └── utils.py         # Utility functions
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── record.py
│   │   ├── article.py
│   │   └── report.py
│   ├── schemas/             # Pydantic schemas
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── record.py
│   │   ├── article.py
│   │   └── auth.py
│   ├── api/                 # API endpoints
│   │   ├── __init__.py
│   │   ├── v1/              # API version 1
│   │   │   ├── __init__.py
│   │   │   ├── auth.py
│   │   │   ├── users.py
│   │   │   ├── records.py
│   │   │   ├── articles.py
│   │   │   └── reports.py
│   │   └── deps.py          # Dependencies
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   ├── user_service.py
│   │   ├── record_service.py
│   │   ├── notification_service.py
│   │   └── analytics_service.py
│   └── middleware/          # Custom middleware
│       ├── __init__.py
│       ├── jwt_middleware.py
│       ├── rate_limit.py
│       └── cors.py
├── migrations/              # Database migrations
├── tests/                   # Test files
│   ├── __init__.py
│   ├── conftest.py          # Test configuration
│   ├── test_auth.py
│   ├── test_users.py
│   ├── test_records.py
│   └── api/
│       ├── __init__.py
│       └── test_v1/
├── scripts/                 # Scripts for deployment, setup, etc.
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── requirements/
│   ├── base.txt             # Common dependencies
│   ├── dev.txt              # Development dependencies
│   └── prod.txt             # Production dependencies
├── .env.example
├── .gitignore
├── README.md
└── pyproject.toml          # Project configuration (if using Poetry)
```

#### Error Handling
```python
# app/core/exceptions.py
from fastapi import HTTPException, status
from typing import Optional

class AlcoLogException(HTTPException):
    """Base exception class for AlcoLog API"""
    def __init__(
        self, 
        status_code: int, 
        detail: str, 
        headers: Optional[dict] = None
    ):
        super().__init__(status_code=status_code, detail=detail, headers=headers)

class UserNotFoundException(AlcoLogException):
    def __init__(self, user_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )

class RecordNotFoundException(AlcoLogException):
    def __init__(self, record_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Record with id {record_id} not found"
        )

class InvalidCredentialsException(AlcoLogException):
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )

# app/api/deps.py
from fastapi import Request
from app.core.exceptions import AlcoLogException
from fastapi.responses import JSONResponse

async def handle_exceptions(request: Request, call_next):
    """Global exception handler middleware"""
    try:
        response = await call_next(request)
        return response
    except AlcoLogException as e:
        # Log the exception
        import logging
        logging.error(f"AlcoLogException: {e.detail}", exc_info=True)
        return JSONResponse(
            status_code=e.status_code,
            content={"detail": e.detail}
        )
    except Exception as e:
        # Log unexpected exceptions
        import logging
        logging.error(f"Unexpected error: {str(e)}", exc_info=True)
        
        # Return generic error response
        from fastapi.responses import JSONResponse
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Internal server error"}
        )
```

#### API Versioning
```python
# app/api/v1/auth.py
from fastapi import APIRouter, Depends, HTTPException
from app.schemas.auth import LoginRequest, TokenResponse
from app.services.user_service import authenticate_user

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=TokenResponse)
async def login(login_request: LoginRequest):
    """Authenticate user and return access token"""
    user = await authenticate_user(login_request.email, login_request.password)
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )
    
    # Generate token
    from app.core.security import create_access_token
    access_token = create_access_token(data={"sub": user.id})
    
    return {"access_token": access_token, "token_type": "bearer"}

# app/api/v2/auth.py (future version)
from fastapi import APIRouter, Depends, HTTPException
from app.schemas.auth_v2 import LoginRequestV2, TokenResponseV2
from app.services.user_service import authenticate_user_v2

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=TokenResponseV2)
async def login_v2(login_request: LoginRequestV2):
    """Enhanced authentication with additional security features"""
    user = await authenticate_user_v2(
        login_request.email, 
        login_request.password,
        device_info=login_request.device_info
    )
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )
    
    # Generate enhanced token
    from app.core.security import create_access_token_v2
    access_token = create_access_token_v2(
        data={"sub": user.id},
        device_id=login_request.device_info.id
    )
    
    # Генерация refresh токена
    from app.core.security import create_refresh_token
    refresh_token = create_refresh_token(data={"sub": user.id})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "refresh_token": refresh_token
    }
```

#### Rate Limiting
```python
# app/middleware/rate_limit.py (enhanced version)
import time
from collections import defaultdict
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Dict, Tuple
import hashlib

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, default_limits: Dict[str, Tuple[int, int]] = None):
        """
        default_limits: словарь с лимитами в формате {'endpoint': (requests, seconds)}
        Например: {'/api/v1/records': (100, 3600)} - 100 запросов в час
        """
        super().__init__(app)
        self.limits = default_limits or {
            "/auth/login": (5, 300),      # 5 попыток входа за 5 минут
            "/auth/register": (2, 3600),   # 2 регистрации в час
            "/api/v1/*": (1000, 3600),    # 1000 запросов к API в час
        }
        self.requests = defaultdict(list)
    
    def _get_client_identifier(self, request: Request) -> str:
        """Получить идентификатор клиента для ограничения частоты запросов"""
        # Приоритет: X-Forwarded-For (если есть), затем X-Real-IP, затем обычный IP
        forwarded_for = request.headers.get("x-forwarded-for")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("x-real-ip")
        if real_ip:
            return real_ip
        
        return request.client.host
    
    def _get_rate_limit_config(self, path: str) -> Tuple[int, int]:
        """Получить конфигурацию ограничения частоты для пути"""
        # Проверяем точное совпадение
        if path in self.limits:
            return self.limits[path]
        
        # Проверяем шаблоны (например, /api/v1/*)
        for pattern, limit in self.limits.items():
            if pattern.endswith('*') and path.startswith(pattern[:-1]):
                return limit
        
        # Возвращаем стандартный лимит
        return (100, 60)  # 100 запросов в минуту
    
    def _clean_old_requests(self, client_id: str, timeframe: int):
        """Удалить старые записи о запросах"""
        now = time.time()
        self.requests[client_id] = [
            req_time for req_time in self.requests[client_id] 
            if now - req_time < timeframe
        ]
    
    async def dispatch(self, request: Request, call_next):
        client_id = self._get_client_identifier(request)
        limit_requests, limit_timeframe = self._get_rate_limit_config(request.url.path)
        
        # Очистить старые запросы
        self._clean_old_requests(client_id, limit_timeframe)
        
        # Проверить лимит
        if len(self.requests[client_id]) >= limit_requests:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail=f"Rate limit exceeded: {limit_requests} requests per {limit_timeframe} seconds"
            )
        
        # Записать время текущего запроса
        self.requests[client_id].append(time.time())
        
        response = await call_next(request)
        return response
```

### 2.10 Testing Strategy

#### Unit Testing
```python
# tests/test_user_service.py
import pytest
from unittest.mock import AsyncMock, MagicMock
from app.services.user_service import UserService
from app.models.user import User
from app.schemas.user import UserCreate

@pytest.fixture
def mock_session():
    session = AsyncMock()
    session.add = MagicMock()
    session.commit = AsyncMock()
    session.refresh = AsyncMock()
    return session

@pytest.mark.asyncio
async def test_create_user(mock_session):
    user_data = UserCreate(
        email="test@example.com",
        password="hashed_password"
    )
    
    created_user = User(
        id="test_id",
        email="test@example.com",
        is_anonymous=False
    )
    
    # Mock the database operations
    mock_session.execute.return_value.scalar_one_or_none.return_value = None
    
    result = await UserService.create_user(mock_session, user_data)
    
    assert result.email == user_data.email
    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()

# tests/conftest.py
import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.pool import StaticPool
from app.database import Base
from app.main import app

@pytest.fixture(scope="session")
def engine():
    return create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        poolclass=StaticPool,
        echo=True,
    )

@pytest.fixture
async def db_session(engine):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    async with AsyncSession(engine) as session:
        yield session
        await session.rollback()

@pytest.fixture
def client(db_session):
    from fastapi.testclient import TestClient
    
    def override_get_db():
        yield db_session
    
    app.dependency_overrides[get_async_session] = override_get_db
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()
```

#### Integration Testing
```python
# tests/api/test_auth.py
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.user_service import create_user

@pytest.fixture
def client():
    from fastapi.testclient import TestClient
    return TestClient(app)

@pytest.mark.asyncio
async def test_user_registration(client):
    response = client.post("/api/v1/auth/register", json={
        "email": "test@example.com",
        "password": "securepassword123"
    })
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

@pytest.mark.asyncio
async def test_user_login_success(client, db_session):
    # Create a test user
    user_data = {
        "email": "login_test@example.com",
        "password": "hashed_password"
    }
    await create_user(db_session, user_data)
    
    response = client.post("/api/v1/auth/login", json={
        "username": "login_test@example.com",
        "password": "hashed_password"
    })
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data

# tests/api/test_records.py
@pytest.mark.asyncio
async def test_create_alcohol_record_authenticated(client, valid_token):
    headers = {"Authorization": f"Bearer {valid_token}"}
    
    response = client.post(
        "/api/v1/records",
        json={
            "date": "2023-10-15T10:30:00Z",
            "consumed": False,
            "notes": "Day 15 of sobriety"
        },
        headers=headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["consumed"] is False
    assert data["notes"] == "Day 15 of sobriety"
```

#### Test Coverage Configuration
```python
# pyproject.toml
[tool.coverage.run]
source = ["app/"]
omit = [
    "*/tests/*",
    "*/venv/*",
    "*/__pycache__/*",
    "app/main.py",  # Main application entry point
    "app/config.py",  # Configuration files
]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "def __repr__",
    "raise AssertionError",
    "raise NotImplementedError",
    "if __name__ == .__main__.:",
]

[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
markers = [
    "slow: marks tests as slow",
    "integration: marks tests as integration tests",
    "unit: marks tests as unit tests"
]
```

### 2.11 Cost Estimation

#### Development Costs
- **Frontend**: 2-3 месяца разработки
- **Backend**: 1-2 месяца настройки
- **Testing**: 1 месяц
- **Deployment**: 2 недели

#### Infrastructure Costs (FastAPI + PostgreSQL)
- **Compute**: ~$30-60/месяц (EC2 instances, 2 vCPU, 4GB RAM)
- **Database**: ~$20-40/месяц (PostgreSQL RDS, db.t3.medium)
- **Cache**: ~$10-20/месяц (ElastiCache Redis)
- **Storage**: ~$5-10/месяц (S3 for static files)
- **Monitoring**: ~$10-20/месяц (Prometheus + Grafana)
- **Total**: ~$75-150/месяц (10 000 активных пользователей)

#### Development Costs
- **Backend Development**: 2-3 месяца (Python/FastAPI)
- **Database Setup**: 2-4 недели (PostgreSQL + миграции)
- **DevOps Setup**: 3-4 недели (Docker + CI/CD)
- **Testing**: 1-2 месяца (unit + integration tests)
- **Total Development Time**: 4-6 месяцев

#### Cost Optimization
- **Reserved Instances**: Скидка за долгосрочное использование
- **Auto-scaling**: Оптимизация под нагрузкой
- **Serverless**: Lambda для периодических задач (опционально)
- **Multi-region**: Географическое распределение для производительности

#### Monetization Strategy
- **Free**: Базовая функциональность
- **Premium**: $2.99/месяц или $19.99/год
  - Расширенная аналитика
  - Экспорт данных
  - Персональные рекомендации
  - Поддержка психолога

### 2.12 Production Best Practices

#### Configuration Management
```python
# app/core/config.py
from typing import Optional
from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    database_url: str = Field(..., alias="DATABASE_URL")
    database_pool_size: int = Field(default=20, alias="DATABASE_POOL_SIZE")
    database_max_overflow: int = Field(default=30, alias="DATABASE_MAX_OVERFLOW")
    
    # Redis
    redis_url: str = Field(..., alias="REDIS_URL")
    
    # JWT
    secret_key: str = Field(..., alias="SECRET_KEY")
    algorithm: str = Field(default="HS256", alias="ALGORITHM")
    access_token_expire_minutes: int = Field(default=30, alias="ACCESS_TOKEN_EXPIRE_MINUTES")
    
    # Application
    app_version: str = Field(default="1.0.0", alias="APP_VERSION")
    debug: bool = Field(default=False, alias="DEBUG")
    environment: str = Field(default="production", alias="ENVIRONMENT")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    
    # Security
    allowed_hosts: list = Field(default=["localhost", "127.0.0.1"], alias="ALLOWED_HOSTS")
    cors_origins: list = Field(default=["*"], alias="CORS_ORIGINS")
    
    # External services
    firebase_credentials_path: Optional[str] = Field(default=None, alias="FIREBASE_CREDENTIALS_PATH")
    firebase_project_id: Optional[str] = Field(default=None, alias="FIREBASE_PROJECT_ID")
    sentry_dsn: Optional[str] = Field(default=None, alias="SENTRY_DSN")
    
    # Performance
    cache_ttl_default: int = Field(default=3600, alias="CACHE_TTL_DEFAULT")
    cache_ttl_long: int = Field(default=86400, alias="CACHE_TTL_LONG")
    
    model_config = {"env_file": ".env"}

settings = Settings()
```

#### Environment-Specific Configurations
```bash
# .env.production
DATABASE_URL=postgresql+asyncpg://user:password@prod-db:5432/alcolog
REDIS_URL=redis://prod-redis:6379
SECRET_KEY=super-long-production-secret-key-here
DEBUG=False
ENVIRONMENT=production
LOG_LEVEL=INFO
SENTRY_DSN=https://your-sentry-dsn-here
```

```bash
# .env.staging
DATABASE_URL=postgresql+asyncpg://user:password@staging-db:5432/alcolog
REDIS_URL=redis://staging-redis:6379
SECRET_KEY=super-long-staging-secret-key-here
DEBUG=True
ENVIRONMENT=staging
LOG_LEVEL=DEBUG
```

#### Health Checks and Monitoring
```python
# app/api/health.py
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import Dict, Any
import time
import logging
from app.database import engine
from sqlalchemy import text

router = APIRouter(prefix="/health", tags=["health"])

class HealthStatus(BaseModel):
    status: str
    timestamp: float
    services: Dict[str, Any]

class DetailedHealthStatus(HealthStatus):
    details: Dict[str, Any]

@router.get("/", response_model=HealthStatus)
async def health_check():
    """Basic health check endpoint"""
    return HealthStatus(
        status="healthy",
        timestamp=time.time(),
        services={
            "api": "running",
            "database": "connected",
            "cache": "connected"
        }
    )

@router.get("/detailed", response_model=DetailedHealthStatus)
async def detailed_health_check():
    """Detailed health check with service connectivity"""
    services_status = {}
    all_healthy = True
    
    # Check database connection
    try:
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
        services_status["database"] = {"status": "healthy", "response_time": "fast"}
    except Exception as e:
        services_status["database"] = {"status": "unhealthy", "error": str(e)}
        all_healthy = False
    
    # Check Redis connection
    try:
        from app.core.cache import cache_service
        await cache_service.set("health_check", "ok", expire=10)
        result = await cache_service.get("health_check")
        services_status["redis"] = {"status": "healthy", "response_time": "fast"}
    except Exception as e:
        services_status["redis"] = {"status": "unhealthy", "error": str(e)}
        all_healthy = False
    
    # Overall status
    status = "healthy" if all_healthy else "unhealthy"
    
    if not all_healthy:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="One or more services are unhealthy"
        )
    
    return DetailedHealthStatus(
        status=status,
        timestamp=time.time(),
        services=services_status,
        details={
            "version": "1.0.0",
            "uptime": "calculated uptime here",
            "environment": "production"
        }
    )

@router.get("/ready")
async def readiness_check():
    """Readiness probe for container orchestration"""
    # Add any startup-dependent checks here
    # For example, check if all required services are initialized
    return {"status": "ready"}
```

#### Security Hardening
```python
# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from app.core.config import settings

# Initialize rate limiter
limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="AlcoLog API",
    description="API для отслеживания употребления алкоголя",
    version=settings.app_version,
    docs_url="/docs" if settings.debug else None,
    redoc_url="/redoc" if settings.debug else None,
    openapi_url="/openapi.json" if settings.debug else None
)

# Add trusted host middleware for security
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=settings.allowed_hosts
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Security: Only expose essential headers
    expose_headers=["Access-Control-Allow-Origin"]
)

# Rate limiting
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Security headers middleware
@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    # Add security headers
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response
```

#### Logging in Production
```python
# app/core/logging.py
import logging
import sys
import json
from pythonjsonlogger import jsonlogger
from app.core.config import settings
from datetime import datetime
import traceback

class ProductionFormatter(jsonlogger.JsonFormatter):
    def add_fields(self, log_record, record, message_dict):
        super().add_fields(log_record, record, message_dict)
        log_record['service'] = 'alcolog-api'
        log_record['version'] = settings.app_version
        log_record['environment'] = settings.environment
        log_record['timestamp'] = datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.%fZ')
        log_record['level'] = record.levelname
        log_record['module'] = record.module
        log_record['function'] = record.funcName
        log_record['line'] = record.lineno
        
        # Add trace ID if available (for distributed tracing)
        # log_record['trace_id'] = get_trace_id()  # Implementation depends on tracing setup

def setup_production_logging():
    """Configure structured logging for production"""
    # Create handler
    handler = logging.StreamHandler(sys.stdout)
    
    # Set formatter
    formatter = ProductionFormatter(
        '%(timestamp)s %(level)s %(service)s %(module)s %(function)s %(line)d %(message)s'
    )
    handler.setFormatter(formatter)
    
    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.handlers = [handler]  # Replace any existing handlers
    root_logger.setLevel(getattr(logging, settings.log_level.upper()))
    
    # Suppress overly verbose third-party loggers
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.error").setLevel(logging.WARNING)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("botocore").setLevel(logging.WARNING)
    
    # Add custom error handler for uncaught exceptions
    def handle_exception(exc_type, exc_value, exc_traceback):
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_traceback)
            return
        
        logging.error(
            "Uncaught exception",
            exc_info=(exc_type, exc_value, exc_traceback)
        )
    
    sys.excepthook = handle_exception

# Error reporting with Sentry
def setup_error_reporting():
    """Initialize error reporting for production"""
    if settings.sentry_dsn:
        import sentry_sdk
        from sentry_sdk.integrations.fastapi import FastApiIntegration
        from sentry_sdk.integrations.sqlalchemy import SqlalchemyIntegration
        
        sentry_sdk.init(
            dsn=settings.sentry_dsn,
            integrations=[
                FastApiIntegration(transaction_style="endpoint"),
                SqlalchemyIntegration(),
            ],
            traces_sample_rate=0.1,  # Adjust based on traffic and budget
            environment=settings.environment,
            release=settings.app_version,
        )

# Initialize logging when module is imported
setup_production_logging()
setup_error_reporting()
```

## 3. Technical Implementation Roadmap

### Phase 1: MVP (1-2 месяца)
- [ ] Настройка проекта React Native
- [ ] Firebase интеграция
- [ ] Анонимная аутентификация
- [ ] Ежедневная отметка (пил/не пил)
- [ ] Локальное хранение данных
- [ ] Базовый UI (1 экран)
- [ ] Push-уведомления

### Phase 2: Core Features (2-3 месяца)
- [ ] История за 7-30 дней
- [ ] Еженедельные отчёты
- [ ] Интеграция статей
- [ ] Календарный вид
- [ ] Настройки уведомлений
- [ ] Адаптивный дизайн

### Phase 3: Advanced Features (3-4 месяца)
- [ ] Premium подписка
- [ ] Расширенная аналитика
- [ ] Интеграция с календарем
- [ ] Экспорт данных
- [ ] Персональные рекомендации
- [ ] A/B тестирование

### Phase 4: Scale & Optimize (2-3 месяца)
- [ ] Performance optimization
- [ ] Advanced analytics
- [ ] API third-party сервисов
- [ ] HealthKit integration
- [ ] Multi-language support

## 4. Risk Assessment

### Technical Risks (Python/FastAPI Stack)
- **Database Performance**: Оптимизация запросов PostgreSQL, индексирование
- **Memory Management**: Утечки памяти в асинхронных приложениях
- **Dependency Security**: Регулярные обновления зависимостей, аудит уязвимостей
- **Scalability Challenges**: Горизонтальное масштабирование, load balancing
- **PostgreSQL Costs**: Превышение лимитов базы данных, оптимизация запросов

### Operational Risks
- **Infrastructure Management**: Сложность управления серверами и базами данных
- **Deployment Complexity**: Docker/Kubernetes настройка и мониторинг
- **Backup Strategy**: Регулярные бэкапы PostgreSQL, disaster recovery
- **Monitoring Overhead**: Необходимость настройки и поддержки системы мониторинга

### Business Risks
- **User retention**: Постоянное улучшение UX и персонализации
- **Market competition**: Дифференциация через уникальные фичи и аналитику
- **Regulatory changes**: Compliance monitoring, GDPR/CCPA требования
- **Monetization**: Тестирование разных моделей подписки

### Mitigation Strategies
- **Code Quality**: Автоматические тесты, code review, static analysis
- **Infrastructure as Code**: Terraform, Ansible для автоматизации
- **Monitoring Setup**: Полный observability стек (Prometheus, Grafana, ELK)
- **Security Audits**: Регулярные penetration testing, security scanning
- **Performance Testing**: Load testing с Locust, k6

## 5. Success Metrics

### Critical Security Notes

**⚠️ ВАЖНО: Обязательные действия перед продакшеном**

1. **SECRET_KEY генерация:**
   ```bash
   # Генерация безопасного ключа
   openssl rand -hex 32
   ```

2. **Environment Variables:**
   ```bash
   # .env.production
   SECRET_KEY=<сгенерированный_64_символьный_ключ>
   DATABASE_URL=postgresql+asyncpg://user:password@host:5432/db
   REDIS_URL=redis://host:6379
   ```

3. **Password Security:**
   - Минимальная длина пароля: 8 символов
   - Требования: заглавные, строчные, цифры, спецсимволы
   - Использовать bcrypt с cost factor >= 12

4. **Rate Limiting:**
   - Login: 5 попыток за 5 минут
   - API: 1000 запросов/час для авторизованных
   - Public endpoints: 100 запросов/минуту

5. **CORS Configuration:**
   - В продакшене указывать конкретные origins
   - Не использовать `["*"]` в production

6. **Database Security:**
   - Использовать SSL подключения к PostgreSQL
   - Ограничить доступ по IP
   - Регулярные бэкапы с шифрованием

### User Engagement
- **Daily active users (DAU)**: Активные пользователи в день
- **Monthly active users (MAU)**: Активные пользователи в месяц
- **Retention rate (7d, 30d)**: Коэффициент удержания
- **Average session duration**: Средняя длительность сессии
- **Daily mark completion rate**: Процент выполнения ежедневных отметок

### Business Metrics
- **Conversion rate (Free → Premium)**: Конверсия в премиум
- **Monthly recurring revenue (MRR)**: Ежемесячный регулярный доход
- **Customer acquisition cost (CAC)**: Стоимость привлечения клиента
- **Lifetime value (LTV)**: Пожизненная ценность клиента
- **Average revenue per user (ARPU)**: Средний доход на пользователя

### Technical Metrics
- **API Response Time**: Время ответа API (< 200ms)
- **Database Query Performance**: Производительность запросов к PostgreSQL
- **Error Rate**: Частота ошибок (< 0.1%)
- **Uptime**: Время доступности (> 99.9%)
- **Memory Usage**: Использование памяти FastAPI приложений
- **Database Connections**: Количество активных соединений с PostgreSQL
- **Cache Hit Rate**: Эффективность Redis кэширования

### FastAPI-Specific Metrics
- **Request Rate**: Скорость обработки запросов
- **Concurrent Users**: Одновременные пользователи
- **Background Task Queue**: Длина очереди фоновых задач
- **FCM Delivery Rate**: Успешная доставка push-уведомлений
- **JWT Token Validation Time**: Валидация JWT токенов

## 6. Performance Optimization Checklist

### Database Optimization
- [x] Композитные индексы для частых запросов
- [x] Оптимизированы N+1 запросы
- [x] Использованы connection pools (pool_size=20, max_overflow=30)
- [x] Async PostgreSQL драйвер (asyncpg)
- [ ] Добавить read-only реплики для чтения
- [ ] Настроить периодический VACUUM ANALYZE

### Caching Strategy
- [x] Redis для кэширования частых запросов
- [x] Декоратор @cached для функций
- [ ] Кэширование статей (TTL: 1 час)
- [ ] Кэширование пользовательских сессий (TTL: 30 минут)
- [ ] Rate limiting через Redis

### API Performance
- [x] GZip сжатие ответов
- [x] Асинхронная обработка запросов
- [ ] Пагинация для списков (records, articles)
- [ ] Оптимизация размера ответов (исключать лишние поля)
- [ ] Использование HTTP/2

### Background Tasks
- [ ] Celery для отправки email
- [ ] APScheduler для еженедельных отчётов
- [ ] Очередь для push-уведомлений
- [ ] Retry механизмы для внешних API

### Monitoring
- [x] Prometheus метрики
- [x] Health checks
- [ ] Sentry для error tracking
- [ ] Grafana дашборды
- [ ] Алерты при high latency

## 7. Known Issues & Future Improvements

### Current Limitations
1. **Streak calculation**: Текущая реализация может быть медленной при большом количестве записей
   - **Решение**: Предварительное вычисление и кэширование streak в БД

2. **Weekly reports**: Генерация отчётов может быть ресурсоёмкой
   - **Решение**: Фоновые задачи с кэшированием результатов

3. **Token storage**: Refresh токены не хранятся в БД
   - **Улучшение**: Добавить таблицу refresh_tokens для отзыва токенов

### Future Enhancements
1. **GraphQL API**: Альтернатива REST для сложных запросов
2. **WebSocket**: Real-time обновления статистики
3. **Full-text search**: PostgreSQL tsvector для поиска по статьям
4. **Data export**: CSV/PDF экспорт для пользователей
5. **Analytics**: Расширенная аналитика с Time-Series DB (TimescaleDB)

### Performance Bottlenecks
1. **High memory usage**: При большом количестве concurrent connections
   - **Mitigation**: Uvicorn workers с ограничением памяти

2. **Database connections**: Истощение пула при пиках нагрузки
   - **Mitigation**: Connection pool monitoring и autoscaling

3. **Cache stampede**: Проблема при истечении TTL популярного ключа
   - **Mitigation**: Lock mechanism или probabilistic early expiration
</environment_details>
</environment_details>