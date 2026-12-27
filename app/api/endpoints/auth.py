from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.user import TokenPair, TokenRefresh, UserCreate, UserLogin
from app.services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["Аутентификация"])


@router.post(
    "/register",
    response_model=TokenPair,
    status_code=status.HTTP_201_CREATED,
    summary="Регистрация нового пользователя",
)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """Регистрирует пользователя и возвращает пару токенов (access и refresh)."""
    return AuthService.register(db, user_data)


@router.post(
    "/login",
    response_model=TokenPair,
    summary="Вход в систему",
)
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    """Проверяет email и пароль, возвращает access_token и refresh_token."""
    return AuthService.login(db, credentials.email, credentials.password)


@router.put(
    "/refresh",
    response_model=TokenPair,
    summary="Обновление пары JWT-токенов",
)
def refresh_tokens(data: TokenRefresh, db: Session = Depends(get_db)):
    """Принимает refresh_token и выдает новую пару токенов."""
    return AuthService.refresh(db, data.refresh_token)
