from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.endpoints import auth, directors, favorites, genres, movies, users
from app.core.config import settings
from app.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Инициализирует таблицы БД и тестовые данные при запуске сервера."""
    init_db()
    yield


app = FastAPI(
    title=settings.PROJECT_NAME,
    description="REST API для каталога фильмов с JWT-авторизацией и избранным.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(movies.router)
app.include_router(genres.router)
app.include_router(directors.router)
app.include_router(favorites.router)


@app.get("/", tags=["Система"], summary="Проверка состояния сервиса")
def root():
    """Возвращает базовую информацию и ссылку на документацию."""
    return {"status": "ok", "docs": "/docs"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
