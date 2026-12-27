from pydantic import BaseModel, ConfigDict, Field


class GenreRead(BaseModel):
    """Схема вывода жанра."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class GenreCreate(BaseModel):
    """Схема для создания жанра."""

    name: str = Field(..., min_length=1, max_length=100)
