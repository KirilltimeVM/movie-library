from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import get_password_hash, verify_password
from app.crud.genre import GenreCRUD
from app.crud.user import UserCRUD
from app.models.user import User
from app.schemas.user import UserChangePassword, UserUpdate


class UserService:
    """Бизнес-логика операций с профилем пользователя."""

    @staticmethod
    def update_profile(db: Session, current_user: User, data: UserUpdate) -> User:
        if data.favorite_genre_id is not None:
            if not GenreCRUD.get_genre(db, data.favorite_genre_id):
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Указанный жанр не найден",
                )

        updated = UserCRUD.update_user(
            db,
            current_user.id,
            first_name=data.first_name.strip() if data.first_name is not None else None,
            last_name=data.last_name.strip() if data.last_name is not None else None,
            favorite_genre_id=data.favorite_genre_id,
        )
        return updated

    @staticmethod
    def change_password(db: Session, current_user: User, data: UserChangePassword) -> None:
        if not verify_password(data.old_password, current_user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Старый пароль введен неверно",
            )
        new_hash = get_password_hash(data.new_password)
        UserCRUD.change_password(db, current_user.id, new_hash)
