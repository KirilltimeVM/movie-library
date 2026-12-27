from typing import Optional

from sqlalchemy.orm import Session

from app.models.movie import Movie


class MovieCRUD:
    """CRUD-операции для работы с фильмами."""

    PAGE_SIZE = 12

    @staticmethod
    def get_movie(db: Session, movie_id: int) -> Optional[Movie]:
        return db.query(Movie).filter(Movie.id == movie_id).first()

    @staticmethod
    def get_movies(
        db: Session,
        page: Optional[int] = None,
        status: Optional[str] = None,
        query: Optional[str] = None,
        genre_id: Optional[int] = None,
        director_id: Optional[int] = None,
        year: Optional[int] = None,
    ) -> list[Movie]:
        q = db.query(Movie)

        if genre_id is not None:
            q = q.filter(Movie.genre_id == genre_id)
        if director_id is not None:
            q = q.filter(Movie.director_id == director_id)
        if year is not None:
            q = q.filter(Movie.year == year)

        if status == "new":
            q = q.order_by(Movie.year.desc(), Movie.id.desc())
        else:
            q = q.order_by(Movie.id.asc())

        if query and query.strip():
            needle = query.strip().lower()
            items = [m for m in q.all() if needle in m.title.lower()]
            if page is not None:
                start = (page - 1) * MovieCRUD.PAGE_SIZE
                return items[start : start + MovieCRUD.PAGE_SIZE]
            return items

        if page is not None:
            offset = (page - 1) * MovieCRUD.PAGE_SIZE
            q = q.offset(offset).limit(MovieCRUD.PAGE_SIZE)

        return q.all()

    @staticmethod
    def create_movie(
        db: Session,
        title: str,
        description: Optional[str],
        trailer: Optional[str],
        year: int,
        rating: float,
        genre_id: int,
        director_id: int,
    ) -> Movie:
        movie = Movie(
            title=title.strip(),
            description=description,
            trailer=trailer,
            year=year,
            rating=rating,
            genre_id=genre_id,
            director_id=director_id,
        )
        db.add(movie)
        db.commit()
        db.refresh(movie)
        return movie
