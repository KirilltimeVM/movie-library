from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class MovieRead(BaseModel):
    """Схема вывода информации о фильме."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str] = None
    trailer: Optional[str] = None
    year: int
    rating: float
    genre_id: int
    director_id: int


class MovieCreate(BaseModel):
    """Схема для создания фильма."""

    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    trailer: Optional[str] = None
    year: int = Field(..., ge=1888, le=2100)
    rating: float = Field(..., ge=0.0, le=10.0)
    genre_id: int
    director_id: int
