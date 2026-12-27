from typing import Optional

from sqlalchemy.orm import Session

from app.models.director import Director


class DirectorCRUD:
    """CRUD-операции для работы с режиссерами."""

    @staticmethod
    def get_director(db: Session, director_id: int) -> Optional[Director]:
        return db.query(Director).filter(Director.id == director_id).first()

    @staticmethod
    def get_all_directors(db: Session) -> list[Director]:
        return db.query(Director).order_by(Director.id.asc()).all()
