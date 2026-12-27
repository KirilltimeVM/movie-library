# API библиотеки фильмов на FastAPI

Backend для каталога фильмов («Фильмотека») с регистрацией/входом на JWT, профилем пользователя, пагинацией, фильтрацией и избранным.

## Стек
- FastAPI + Uvicorn
- SQLAlchemy ORM + SQLite
- Pydantic v2
- PyJWT + Passlib
- Pytest

## Запуск проекта

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Документация Swagger UI доступна после запуска по адресу: `http://127.0.0.1:8000/docs`

## Запуск тестов

```bash
pytest -v
```

## Основные эндпоинты
- `POST /auth/register`, `POST /auth/login`, `PUT /auth/refresh` — регистрация, вход и обновление JWT
- `GET /users/me`, `PATCH /users/me`, `PUT /users/me/password`, `GET /users/me/favorites` — профиль и избранное (JWT)
- `GET /movies`, `GET /movies/{movie_id}` — список фильмов (`page`, `status=new`, `query`, `genre_id`, `director_id`, `year`)
- `GET /genres`, `GET /genres/{genre_id}` — жанры
- `GET /directors`, `GET /directors/{director_id}` — режиссеры
- `POST /favorites/movies/{movie_id}`, `DELETE /favorites/movies/{movie_id}` — управление избранным (JWT)
