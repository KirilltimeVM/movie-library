from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import create_access_token, create_refresh_token, decode_token
from app.crud.genre import GenreCRUD
from app.crud.user import UserCRUD
from app.schemas.user import TokenPair, UserCreate


class AuthService:
    """Сервис регистрации, входа и обновления JWT-токенов."""

    @staticmethod
    def _build_token_pair(user_id: int) -> TokenPair:
        payload = {"sub": str(user_id)}
        return TokenPair(
            access_token=create_access_token(payload),
            refresh_token=create_refresh_token(payload),
        )

    @staticmethod
    def register(db: Session, user_data: UserCreate) -> TokenPair:
        if UserCRUD.get_user_by_email(db, user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Пользователь с таким email уже зарегистрирован",
            )

        if user_data.favorite_genre_id is not None:
            if not GenreCRUD.get_genre(db, user_data.favorite_genre_id):
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Указанный любимый жанр не найден",
                )

        user = UserCRUD.create_user(
            db=db,
            email=user_data.email,
            password=user_data.password,
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            favorite_genre_id=user_data.favorite_genre_id,
        )
        return AuthService._build_token_pair(user.id)

    @staticmethod
    def login(db: Session, email: str, password: str) -> TokenPair:
        user = UserCRUD.authenticate_user(db, email, password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Неверный email или пароль",
            )
        return AuthService._build_token_pair(user.id)

    @staticmethod
    def refresh(db: Session, refresh_token: str) -> TokenPair:
        payload = decode_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Недействительный или истекший refresh-токен",
            )
        try:
            user_id = int(payload["sub"])
        except (KeyError, ValueError, TypeError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Некорректный токен",
            )

        user = UserCRUD.get_user_by_id(db, user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Пользователь не найден",
            )
        return AuthService._build_token_pair(user.id)
