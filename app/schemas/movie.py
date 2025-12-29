from datetime import datetime
from typing import List
from pydantic import BaseModel, Field


class DirectorMini(BaseModel):
    id: int
    name: str


class DirectorFull(BaseModel):
    id: int
    name: str
    birth_year: int | None = None
    description: str | None = None


class MovieListItem(BaseModel):
    id: int
    title: str
    release_year: int | None = None
    director: DirectorMini
    genres: List[str] = Field(default_factory=list)
    average_rating: float | None = None
    ratings_count: int = 0


class MoviesListData(BaseModel):
    page: int
    page_size: int
    total_items: int
    items: List[MovieListItem]


class MovieDetailData(BaseModel):
    id: int
    title: str
    release_year: int | None = None
    director: DirectorFull
    genres: List[str] = Field(default_factory=list)
    cast: str | None = None
    average_rating: float | None = None
    ratings_count: int = 0


class RatingCreate(BaseModel):
    score: int


class RatingCreatedData(BaseModel):
    rating_id: int
    movie_id: int
    score: int
    created_at: datetime
