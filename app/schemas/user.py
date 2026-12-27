from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    """Схема для регистрации пользователя."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "email": "user@example.com",
                "password": "password123",
                "first_name": "Иван",
                "last_name": "Иванов",
                "favorite_genre_id": 1,
            }
        }
    )

    email: EmailStr
    password: str = Field(..., min_length=6, max_length=100)
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    favorite_genre_id: Optional[int] = Field(None, ge=1)


class UserRead(BaseModel):
    """Схема профиля пользователя без пароля."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    first_name: str
    last_name: str
    favorite_genre_id: Optional[int] = None


class UserUpdate(BaseModel):
    """Схема для обновления данных профиля."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "first_name": "Сергей",
                "last_name": "Петров",
                "favorite_genre_id": 2,
            }
        }
    )

    first_name: Optional[str] = Field(None, min_length=1, max_length=100)
    last_name: Optional[str] = Field(None, min_length=1, max_length=100)
    favorite_genre_id: Optional[int] = Field(None, ge=1)


class UserChangePassword(BaseModel):
    """Схема для смены пароля."""

    old_password: str = Field(..., min_length=1)
    new_password: str = Field(..., min_length=6, max_length=100)


class UserLogin(BaseModel):
    """Схема для входа пользователя."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "email": "user@example.com",
                "password": "password123",
            }
        }
    )

    email: EmailStr
    password: str = Field(..., min_length=1)


class TokenRefresh(BaseModel):
    """Схема для обновления пары JWT-токенов."""

    refresh_token: str


class TokenPair(BaseModel):
    """Схема ответа с парой JWT-токенов."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
