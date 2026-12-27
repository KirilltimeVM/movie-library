from sqlalchemy import create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

from app.core.config import settings

connect_args = {"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(settings.DATABASE_URL, connect_args=connect_args)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Генератор сессии БД для зависимостей FastAPI."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def seed_initial_data(db: Session) -> None:
    """Заполняет БД начальными жанрами, режиссерами и фильмами, если она пуста."""
    from app.models.director import Director
    from app.models.genre import Genre
    from app.models.movie import Movie

    if db.query(Genre).first():
        return

    genres = [
        Genre(name="Фантастика"),
        Genre(name="Драма"),
        Genre(name="Криминал"),
        Genre(name="Комедия"),
        Genre(name="Триллер"),
    ]
    directors = [
        Director(name="Кристофер Нолан"),
        Director(name="Квентин Тарантино"),
        Director(name="Дени Вильнев"),
        Director(name="Дэвид Финчер"),
        Director(name="Гай Ричи"),
    ]
    db.add_all(genres + directors)
    db.commit()
    for item in genres + directors:
        db.refresh(item)

    sample_movies = [
        ("Начало", "Профессиональный вор проникает в сны людей.", "https://example.com/inception", 2010, 8.8, genres[0].id, directors[0].id),
        ("Интерстеллар", "Экспедиция сквозь червоточину в поисках нового дома.", "https://example.com/interstellar", 2014, 8.7, genres[0].id, directors[0].id),
        ("Темный рыцарь", "Бэтмен сталкивается с Джокером в Готэме.", "https://example.com/dark-knight", 2008, 9.0, genres[4].id, directors[0].id),
        ("Оппенгеймер", "История создателя атомной бомбы.", "https://example.com/oppenheimer", 2023, 8.4, genres[1].id, directors[0].id),
        ("Криминальное чтиво", "Переплетенные истории преступного мира Лос-Анджелеса.", "https://example.com/pulp-fiction", 1994, 8.9, genres[2].id, directors[1].id),
        ("Бесславные ублюдки", "Диверсионный отряд в оккупированной Франции.", "https://example.com/inglourious", 2009, 8.4, genres[1].id, directors[1].id),
        ("Однажды в Голливуде", "Закат золотой эры Голливуда в 1969 году.", "https://example.com/hollywood", 2019, 7.7, genres[3].id, directors[1].id),
        ("Дюна", "Борьба за пустынную планету Арракис.", "https://example.com/dune", 2021, 8.0, genres[0].id, directors[2].id),
        ("Дюна: Часть вторая", "Продолжение саги о Поле Атрейдесе.", "https://example.com/dune2", 2024, 8.6, genres[0].id, directors[2].id),
        ("Бегущий по лезвию 2049", "Новый бегущий раскрывает давнюю тайну.", "https://example.com/br2049", 2017, 8.0, genres[0].id, directors[2].id),
        ("Прибытие", "Лингвист пытается понять язык пришельцев.", "https://example.com/arrival", 2016, 7.9, genres[0].id, directors[2].id),
        ("Бойцовский клуб", "Офисный работник создает подпольный клуб.", "https://example.com/fight-club", 1999, 8.8, genres[1].id, directors[3].id),
        ("Семь", "Два детектива расследуют серию преступлений.", "https://example.com/se7en", 1995, 8.6, genres[4].id, directors[3].id),
        ("Большой куш", "Криминальная комедия вокруг украденного алмаза.", "https://example.com/snatch", 2000, 8.3, genres[3].id, directors[4].id),
        ("Джентльмены", "Британский наркобарон пытается продать свой бизнес.", "https://example.com/gentlemen", 2019, 7.8, genres[2].id, directors[4].id),
    ]
    movies = [
        Movie(
            title=t,
            description=desc,
            trailer=tr,
            year=yr,
            rating=rt,
            genre_id=gid,
            director_id=did,
        )
        for t, desc, tr, yr, rt, gid, did in sample_movies
    ]
    db.add_all(movies)
    db.commit()


def init_db() -> None:
    """Создает таблицы в БД и загружает тестовые данные."""
    import app.models  # noqa: F401

    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_initial_data(db)
    finally:
        db.close()
