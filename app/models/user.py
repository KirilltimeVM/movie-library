from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    """Модель пользователя."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    favorite_genre_id = Column(Integer, ForeignKey("genres.id"), nullable=True)

    favorite_genre = relationship("Genre")
    favorite_movies = relationship(
        "Movie",
        secondary="favorites",
        back_populates="favorited_by",
    )
