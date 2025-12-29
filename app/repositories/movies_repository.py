from __future__ import annotations

from typing import List, Optional

from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.models.genre import Genre
from app.models.movie import Movie


class MoviesRepository:
    def __init__(self, db: Session):
        self.db = db

    def _base_stmt(self):
        return select(Movie).options(
            selectinload(Movie.director),
            selectinload(Movie.genres),
            selectinload(Movie.ratings),
        )

    def count_movies_filtered(self, title: Optional[str], release_year: Optional[int], genre: Optional[str]) -> int:
        stmt = select(func.count(func.distinct(Movie.id))).select_from(Movie)
        if genre:
            stmt = stmt.join(Movie.genres)
        if title:
            stmt = stmt.where(Movie.title.ilike(f"%{title}%"))
        if release_year is not None:
            stmt = stmt.where(Movie.release_year == release_year)
        if genre:
            stmt = stmt.where(Genre.name.ilike(genre))
        return int(self.db.execute(stmt).scalar_one())

    def list_movies_paginated_filtered(
        self,
        page: int,
        page_size: int,
        title: Optional[str],
        release_year: Optional[int],
        genre: Optional[str],
    ) -> List[Movie]:
        offset = (page - 1) * page_size
        stmt = self._base_stmt()
        if genre:
            stmt = stmt.join(Movie.genres)
        if title:
            stmt = stmt.where(Movie.title.ilike(f"%{title}%"))
        if release_year is not None:
            stmt = stmt.where(Movie.release_year == release_year)
        if genre:
            stmt = stmt.where(Genre.name.ilike(genre))
        stmt = stmt.distinct(Movie.id).order_by(Movie.id.asc()).offset(offset).limit(page_size)
        return list(self.db.execute(stmt).scalars().all())

    def get_movie_by_id(self, movie_id: int) -> Movie | None:
        stmt = self._base_stmt().where(Movie.id == movie_id)
        return self.db.execute(stmt).scalars().first()
