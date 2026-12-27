from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.crud.favorite import FavoriteCRUD
from app.crud.movie import MovieCRUD
from app.database import get_db
from app.models.user import User

router = APIRouter(prefix="/favorites", tags=["Избранное"])


@router.post(
    "/movies/{movie_id}",
    status_code=status.HTTP_201_CREATED,
    summary="Добавить фильм в избранное",
)
def add_favorite(
    movie_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Добавляет указанный фильм в список избранного текущего пользователя."""
    if not MovieCRUD.get_movie(db, movie_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Фильм не найден",
        )
    if FavoriteCRUD.is_favorite(db, current_user.id, movie_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Фильм уже находится в избранном",
        )
    FavoriteCRUD.add_favorite_movie(db, current_user.id, movie_id)
    return {"message": "Фильм добавлен в избранное"}


@router.delete(
    "/movies/{movie_id}",
    summary="Удалить фильм из избранного",
)
def remove_favorite(
    movie_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Удаляет фильм из списка избранного текущего пользователя."""
    removed = FavoriteCRUD.remove_favorite_movie(db, current_user.id, movie_id)
    if not removed:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Фильм не найден в избранном",
        )
    return {"message": "Фильм удален из избранного"}
