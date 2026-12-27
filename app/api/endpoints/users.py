from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.crud.favorite import FavoriteCRUD
from app.database import get_db
from app.models.user import User
from app.schemas.movie import MovieRead
from app.schemas.user import UserChangePassword, UserRead, UserUpdate
from app.services.user import UserService

router = APIRouter(prefix="/users", tags=["Пользователи"])


@router.get(
    "/me",
    response_model=UserRead,
    summary="Профиль текущего пользователя",
)
def read_current_user(current_user: User = Depends(get_current_user)):
    """Возвращает данные авторизованного пользователя (без пароля)."""
    return current_user


@router.patch(
    "/me",
    response_model=UserRead,
    summary="Обновление профиля",
)
def update_current_user(
    data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Обновляет имя, фамилию и/или любимый жанр текущего пользователя."""
    return UserService.update_profile(db, current_user, data)


@router.put(
    "/me/password",
    summary="Смена пароля",
)
def change_password(
    data: UserChangePassword,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Проверяет старый пароль и устанавливает новый."""
    UserService.change_password(db, current_user, data)
    return {"message": "Пароль успешно обновлен"}


@router.get(
    "/me/favorites",
    response_model=list[MovieRead],
    summary="Избранные фильмы пользователя",
)
def get_user_favorites(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Возвращает список фильмов, добавленных текущим пользователем в избранное."""
    return FavoriteCRUD.get_favorites(db, current_user.id)
