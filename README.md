# Лабораторная работа №12 — Разработка приложения с помощью ИИ (CRM)

**Студент:** Ву Тьен Минь
**Группа:** 221331
**Вариант:** 6 — CRM: сделки, клиенты, активности

---

## Описание

REST API для предметной области «CRM: сделки, клиенты, активности» на FastAPI с базой PostgreSQL (в тестах — SQLite).
Изменяющие запросы защищены API-ключом, схема базы ведётся миграциями Alembic.

## Стек технологий

- **Backend:** Python 3.12, FastAPI, SQLAlchemy, Alembic, Pydantic
- **БД:** PostgreSQL 16 (Docker), SQLite для разработки и тестов
- **Тесты:** pytest, pytest-cov
- **Развёртывание:** Docker, docker-compose

## Выполненные задания

| № | Задание | Статус | Где |
|---|---|---|---|
| 1 | CRUD на FastAPI, валидация Pydantic | ✅ | `app/` |
| 2 | Тесты pytest, покрытие | ✅ | `tests/` |
| 3 | Рефакторинг плохого кода | ✅ | `bad_code/`, `docs/ai_notes.md` |
| 4 | Dockerfile и docker-compose (приложение + PostgreSQL), переменные окружения | ✅ | `Dockerfile`, `docker-compose.yml`, `.env.example` |
| 5 | Объяснение бизнес-логики: `weighted_amount` / `forecast` — прогноз выручки по сделкам с учётом этапа и вероятности | ✅ | `docs/ai_notes.md` |
| 6 | Документация | ✅ | `README.md` |
| 7 | Миграции Alembic: связи один-ко-многим, индексы | ✅ | `migrations/` |
| 8 | Поиск и исправление уязвимостей | ✅ | `app/security.py`, `docs/ai_notes.md` |
| 9 | SQL-отчёт: топ-10 клиентов по сумме выигранных сделок | ✅ | `app/reports.sql` |
| 10 | Регулярное выражение: российский мобильный телефон | ✅ | `regex_check.py` |

## Установка и запуск

Через Docker (приложение + PostgreSQL, миграции применяются при старте):

```bash
git clone https://github.com/bururi665/LR12_6.git
cd LR12_6
cp .env.example .env
docker compose up --build
```

Локально на SQLite:

```bash
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

API-документация: http://localhost:8000/docs. `GET`-запросы открыты, `POST`/`PUT`/`DELETE` требуют заголовок
`X-API-Key` (значение — `API_KEY` из `.env`).

## Структура проекта

```
app/            # модели, схемы, сервисы, эндпоинты, SQL-отчёт, API-ключ
migrations/     # Alembic
bad_code/       # исходный и отрефакторенный код (задание 3)
tests/          # pytest
docs/           # заметки по заданиям 3, 5, 8, 9
```

## Тесты

```bash
pytest --cov=app
```

**Результат:** 35 тестов — все прошли
Покрытие: 96%
