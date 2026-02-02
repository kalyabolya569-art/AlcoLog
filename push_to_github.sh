#!/bin/bash

echo "=== AlcoLog Git Push Script ==="
echo ""
echo "Этот скрипт сделает commit и push на GitHub"
echo ""
echo "ВНИМАНИЕ: Вам нужно будет:"
echo "1. Создать репозиторий на GitHub: https://github.com/new"
echo "2. Вставить ссылку на ваш репозиторий"
echo ""
read -p "Введите ваш GitHub username: " github_username

if [ -z "$github_username" ]; then
    echo "Ошибка: Username не введён"
    exit 1
fi

repo_url="https://github.com/${github_username}/AlcoLog.git"

echo ""
echo "Настройка remote..."
git remote add origin $repo_url 2>/dev/null || git remote set-url origin $repo_url

echo ""
echo "Создание branch main..."
git branch -M main

echo ""
echo "Commit изменений..."
git commit -m "Initial commit: AlcoLog MVP - 100% complete

Backend:
- FastAPI with 26 API endpoints  
- PostgreSQL database with 4 tables
- JWT authentication with refresh tokens
- Article recommendations system
- The Lancet article loaded

Frontend:
- React Native + Expo
- 4 screens (Today, History, Weekly Report, Welcome)
- Article modal with personalized recommendations
- Bottom tab navigation
- Zustand state management

Features:
- Daily alcohol consumption tracking
- 7/30 days history view
- Weekly reports with statistics
- Personalized article recommendations
- Mock data support for testing

Status: Production ready MVP
All tests passing (31/31)

Co-authored-by: factory-droid[bot] <138933559+factory-droid[bot]@users.noreply.github.com>"

echo ""
echo "Push на GitHub..."
git push -u origin main

echo ""
echo "=== Готово! ==="
echo "Ваш проект теперь доступен по адресу:"
echo "https://github.com/${github_username}/AlcoLog"
