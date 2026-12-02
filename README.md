# DevSecOps Final Project

## Описание
Проект представляет собой систему из двух сервисов, запускаемых через Docker Compose:
1. **web** — приложение на Python (FastAPI), которое отдает приветствие и принимает задачи.
2. **db** — база данных PostgreSQL 16.

## Запуск
```bash
docker compose up --build -d
