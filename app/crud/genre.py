from typing import Optional

from sqlalchemy.orm import Session

from app.models.genre import Genre


class GenreCRUD:
    """CRUD-операции для работы с жанрами."""

    @staticmethod
    def get_genre(db: Session, genre_id: int) -> Optional[Genre]:
        return db.query(Genre).filter(Genre.id == genre_id).first()

    @staticmethod
    def get_all_genres(db: Session) -> list[Genre]:
        return db.query(Genre).order_by(Genre.id.asc()).all()
