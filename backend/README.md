# AlcoLog Backend

Backend API для AlcoLog приложения - отслеживания употребления алкоголя.

## Стек технологий

- **Python** 3.9+
- **FastAPI** 0.115+ - асинхронный фреймворк
- **SQLAlchemy** 2.0+ - ORM
- **PostgreSQL** 15+ - база данных
- **Redis** 7+ - кэширование
- **Pydantic** 2.0+ - валидация данных

## Структура проекта

```
backend/
├── app/
│   ├── core/           # Конфигурация, исключения, логирование
│   ├── models/         # SQLAlchemy модели
│   ├── schemas/        # Pydantic схемы
│   ├── api/v1/         # API endpoints
│   ├── services/       # Бизнес-логика
│   └── middleware/     # Custom middleware
├── tests/              # Тесты
├── migrations/         # Alembic миграции
└── requirements.txt    # Зависимости
```

## Установка и запуск

### 1. Клонирование и создание виртуального окружения

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# или
venv\Scripts\activate  # Windows
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Настройка переменных окружения

```bash
cp .env.example .env
# Отредактируйте .env при необходимости
```

### 4. Запуск PostgreSQL и Redis

```bash
# macOS с Homebrew
brew services start postgresql@15
brew services start redis

# Или через Docker
docker-compose up -d db redis
```

### 5. Создание базы данных

```bash
psql -U postgres -c "CREATE DATABASE alcolog;"
```

### 6. Запуск миграций

```bash
alembic upgrade head
```

### 7. Запуск приложения

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API документация будет доступна по адресу: http://localhost:8000/docs

## Тестирование

```bash
# Запуск всех тестов
pytest tests/ -v

# С покрытием
pytest tests/ --cov=app --cov-report=html

# Конкретные тесты
pytest tests/test_main.py -v
```

## Health Check endpoints

- `GET /health` - базовая проверка
- `GET /health/ready` - readiness probe
- `GET /health/live` - liveness probe
- `GET /health/detailed` - детальная проверка всех сервисов

## Текущий статус

### ✅ Завершено (Этапы 0-2)

- [x] Структура проекта
- [x] Конфигурация приложения
- [x] Модели базы данных (User, AlcoholRecord, Article, WeeklyReport)
- [x] Health check endpoints
- [x] Базовые тесты

### 🚧 В разработке (Этапы 3-8)

- [ ] Аутентификация и JWT токены
- [ ] API endpoints для всех ресурсов
- [ ] Push-уведомления (Firebase)
- [ ] Еженедельные отчёты
- [ ] Тестирование и оптимизация

## Развёртывание

### Docker

```bash
docker-compose up -d
```

### Ручной деплой

```bash
# Сборка
pip install -r requirements.txt

# Миграции
alembic upgrade head

# Запуск через gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

## Лицензия

MIT
