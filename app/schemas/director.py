from pydantic import BaseModel, ConfigDict, Field


class DirectorRead(BaseModel):
    """Схема вывода режиссера."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class DirectorCreate(BaseModel):
    """Схема для создания режиссера."""

    name: str = Field(..., min_length=1, max_length=100)
