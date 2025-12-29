from __future__ import annotations

from typing import List, Optional

from app.exceptions.responses import failure
from app.repositories.movies_repository import MoviesRepository
from app.schemas.movie import (
    DirectorFull,
    DirectorMini,
    MovieDetailData,
    MovieListItem,
    MoviesListData,
)


class MoviesService:
    def __init__(self, repo: MoviesRepository):
        self.repo = repo

    @staticmethod
    def _avg_and_count(scores: List[int]) -> tuple[float | None, int]:
        if not scores:
            return None, 0
        return sum(scores) / len(scores), len(scores)

    def list_movies(
        self,
        page: int,
        page_size: int,
        title: Optional[str],
        release_year: Optional[int],
        genre: Optional[str],
    ) -> MoviesListData:
        total = self.repo.count_movies_filtered(title=title, release_year=release_year, genre=genre)
        movies = self.repo.list_movies_paginated_filtered(
            page=page,
            page_size=page_size,
            title=title,
            release_year=release_year,
            genre=genre,
        )

        items: List[MovieListItem] = []
        for m in movies:
            scores = [r.score for r in (m.ratings or [])]
            avg, cnt = self._avg_and_count(scores)
            director = DirectorMini(id=m.director.id, name=m.director.name)  # type: ignore[union-attr]
            items.append(
                MovieListItem(
                    id=m.id,
                    title=m.title,
                    release_year=m.release_year,
                    director=director,
                    genres=[g.name for g in (m.genres or [])],
                    average_rating=avg,
                    ratings_count=cnt,
                )
            )

        return MoviesListData(page=page, page_size=page_size, total_items=total, items=items)

    def get_movie_detail(self, movie_id: int) -> MovieDetailData:
        movie = self.repo.get_movie_by_id(movie_id)
        if movie is None:
            raise failure(404, "Movie not found")

        scores = [r.score for r in (movie.ratings or [])]
        avg, cnt = self._avg_and_count(scores)

        director = DirectorFull(
            id=movie.director.id,  # type: ignore[union-attr]
            name=movie.director.name,  # type: ignore[union-attr]
            birth_year=movie.director.birth_year,  # type: ignore[union-attr]
            description=movie.director.description,  # type: ignore[union-attr]
        )

        return MovieDetailData(
            id=movie.id,
            title=movie.title,
            release_year=movie.release_year,
            director=director,
            genres=[g.name for g in (movie.genres or [])],
            cast=movie.cast,
            average_rating=avg,
            ratings_count=cnt,
        )
