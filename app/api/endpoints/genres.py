from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.crud.genre import GenreCRUD
from app.database import get_db
from app.schemas.genre import GenreRead

router = APIRouter(prefix="/genres", tags=["Жанры"])


@router.get(
    "",
    response_model=list[GenreRead],
    summary="Список всех жанров",
)
def list_genres(db: Session = Depends(get_db)):
    """Возвращает список всех жанров из базы данных."""
    return GenreCRUD.get_all_genres(db)


@router.get(
    "/{genre_id}",
    response_model=GenreRead,
    summary="Информация о жанре",
)
def get_genre(genre_id: int, db: Session = Depends(get_db)):
    """Возвращает жанр по ID или ошибку 404."""
    genre = GenreCRUD.get_genre(db, genre_id)
    if not genre:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Жанр не найден",
        )
    return genre
