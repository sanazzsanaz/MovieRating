from sqlalchemy.orm import Session
from app.models.rating import MovieRating


class RatingsRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_rating(self, movie_id: int, score: int) -> MovieRating:
        rating = MovieRating(movie_id=movie_id, score=score)
        self.db.add(rating)
        self.db.commit()
        self.db.refresh(rating)
        return rating
