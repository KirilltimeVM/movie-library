from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.crud.movie import MovieCRUD
from app.database import get_db
from app.schemas.movie import MovieRead

router = APIRouter(prefix="/movies", tags=["Фильмы"])


@router.get(
    "",
    response_model=list[MovieRead],
    summary="Список фильмов",
)
def list_movies(
    page: Optional[int] = Query(None, ge=1, description="Номер страницы (по 12 фильмов)"),
    status_filter: Optional[str] = Query(None, alias="status", description="Передайте 'new' для сортировки новинок"),
    query: Optional[str] = Query(None, description="Поиск по названию фильма"),
    genre_id: Optional[int] = Query(None, ge=1, description="Фильтр по ID жанра"),
    director_id: Optional[int] = Query(None, ge=1, description="Фильтр по ID режиссера"),
    year: Optional[int] = Query(None, ge=1888, description="Фильтр по году выпуска"),
    db: Session = Depends(get_db),
):
    """Возвращает список фильмов с поддержкой пагинации, сортировки новинок и фильтров."""
    return MovieCRUD.get_movies(
        db=db,
        page=page,
        status=status_filter,
        query=query,
        genre_id=genre_id,
        director_id=director_id,
        year=year,
    )


@router.get(
    "/{movie_id}",
    response_model=MovieRead,
    summary="Подробная информация о фильме",
)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    """Возвращает фильм по ID или ошибку 404."""
    movie = MovieCRUD.get_movie(db, movie_id)
    if not movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Фильм не найден",
        )
    return movie
