from sqlalchemy import Column, ForeignKey, Integer

from app.database import Base


class Favorite(Base):
    """Промежуточная таблица избранных фильмов (многие-ко-многим)."""

    __tablename__ = "favorites"

    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    movie_id = Column(Integer, ForeignKey("movies.id", ondelete="CASCADE"), primary_key=True)
