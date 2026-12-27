import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Настройки приложения, загружаемые из .env."""

    PROJECT_NAME: str = "API библиотеки фильмов"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./movie_library.db")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "super-secret-dev-key-change-me-min-32b")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    REFRESH_TOKEN_EXPIRE_DAYS: int = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7"))


settings = Settings()
