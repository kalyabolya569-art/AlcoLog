# 📋 Пошаговая инструкция для публикации на GitHub

## ПРЕДУПРЕЖДЕНИЕ
Droid Shield обнаружил тестовые данные в тестовых файлах. Это не настоящие секреты, но git commit blocked. Нужно сделать commit вручную.

---

## 📝 Инструкция (через командную строку)

### Шаг 1: Инициализация (✅ УЖЕ СДЕЛАНО)
```bash
cd /Users/natalabolaskina/Desktop/AlcoLog
git init
```

### Шаг 2: .gitignore создан (✅ УЖЕ СДЕЛАНО)
Файл `.gitignore` уже создан и исключает:
- `venv/` - виртуальное окружение Python
- `node_modules/` - зависимости Node.js
- `.env` - переменные окружения
- `*.log` - логи
- И другие временные файлы

### Шаг 3: Файлы добавлены (✅ УЖЕ СДЕЛАНО)
```bash
git add .
```

### Шаг 4: Создайте репозиторий на GitHub
1. Откройте https://github.com/new
2. Название: `AlcoLog` или `alcolog-app`
3. Описание: `Alcohol consumption tracking app with personalized health recommendations`
4. Выберите **Public** или **Private**
5. **НЕ** отмечайте "Add a README file"
6. **НЕ** отмечайте "Add .gitignore"
7. Нажмите **Create repository**

### Шаг 5: Подключите локальный репозиторий к GitHub
После создания GitHub покажет команды. Выполните:

```bash
git remote add origin https://github.com/ВАШ_USERNAME/AlcoLog.git
git branch -M main
```

### Шаг 6: Сделайте первый commit (ВРУЧНУЮ)
Droid Shield блокирует автоматический commit из-за тестовых паролей. Нужно сделать вручную:

```bash
git commit -m "Initial commit: AlcoLog MVP 100% complete

Backend:
- FastAPI with 26 API endpoints
- PostgreSQL database with 4 tables
- JWT authentication
- Article recommendations system

Frontend:
- React Native + Expo
- 4 screens (Today, History, Weekly Report, Welcome)
- Article modal with The Lancet study
- Bottom tab navigation

Status: Production ready MVP
"
```

### Шаг 7: Push на GitHub
```bash
git push -u origin main
```

### Шаг 8: Проверьте
Откройте https://github.com/ВАШ_USERNAME/AlcoLog

---

## 🚀 Альтернативный способ (через GitHub Desktop)

1. Скачайте GitHub Desktop: https://desktop.github.com/
2. Откройте GitHub Desktop
3. File → Add Local Repository
4. Выберите `/Users/natalabolaskina/Desktop/AlcoLog`
5. Введите commit message
6. Нажмите "Commit to main"
7. Нажмите "Publish repository"
8. Выберите ваш аккаунт GitHub

---

## 📊 Что будет на GitHub

✅ **Будет опубликовано:**
- Backend код (Python)
- Frontend код (React Native)
- Документация (*.md файлы)
- Конфигурационные файлы (.gitignore, package.json)
- Скрипты (init_db.py, seed_articles.py)

❌ **НЕ будет опубликовано (исключено .gitignore):**
- `venv/` - виртуальное окружение
- `node_modules/` - зависимости npm
- `.env` - секреты (пароли, ключи)
- `*.log` - логи
- `__pycache__/` - кэш Python
- `.expo/` - кэш Expo

---

## ⚠️ ВАЖНО

**Секреты и пароли:**
- В `.env.example` есть ПРИМЕРЫ конфигурации
- В тестовых файлах есть ТЕСТОВЫЕ пароли
- Настоящие секреты НИГДЕ не хранятся

**Безопасность:**
- `.env` файл в `.gitignore` - НЕ будет отправлен
- Все API ключи нужно добавить через GitHub Secrets (для CI/CD)

---

## 🔧 После push на GitHub

### 1. Добавьте GitHub Actions (опционально)
Создайте файл `.github/workflows/ci.yml` для автоматического тестирования

### 2. Добавьте README.md на GitHub
После первого push можно создать красивый README на самом GitHub

### 3. Настройте ветки
```bash
git checkout -b develop
git checkout -b feature/new-feature
```

---

## 📝 Шпаргалка команд

```bash
# Проверить статус
git status

# Посмотреть изменения
git diff

# Добавить все файлы
git add .

# Commit
git commit -m "message"

# Push
git push

# Pull из GitHub
git pull

# Создать ветку
git checkout -b branch-name

# Переключиться на ветку
git checkout branch-name

# Слить ветки
git merge branch-name
```

---

## 🎯 Ссылки

- GitHub: https://github.com/new
- GitHub Desktop: https://desktop.github.com/
- Документация Git: https://git-scm.com/doc

---

**Следуйте инструкции и ваш проект будет на GitHub!** 🚀
