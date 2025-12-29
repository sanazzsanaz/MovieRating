from __future__ import annotations

from app.exceptions.responses import failure
from app.repositories.movies_repository import MoviesRepository
from app.repositories.ratings_repository import RatingsRepository
from app.schemas.movie import RatingCreatedData


class RatingsService:
    def __init__(self, movies_repo: MoviesRepository, ratings_repo: RatingsRepository):
        self.movies_repo = movies_repo
        self.ratings_repo = ratings_repo

    def add_rating(self, movie_id: int, score: int) -> RatingCreatedData:
        if score < 1 or score > 10:
            raise failure(422, "Score must be an integer between 1 and 10")

        movie = self.movies_repo.get_movie_by_id(movie_id)
        if movie is None:
            raise failure(404, "Movie not found")

        rating = self.ratings_repo.create_rating(movie_id=movie_id, score=score)
        return RatingCreatedData(
            rating_id=rating.id,
            movie_id=rating.movie_id,
            score=rating.score,
            created_at=rating.created_at,
        )
