from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.repositories.movies_repository import MoviesRepository
from app.repositories.ratings_repository import RatingsRepository
from app.schemas.common import SuccessResponse
from app.schemas.movie import RatingCreate, RatingCreatedData
from app.services.ratings_service import RatingsService

router = APIRouter(prefix="/api/v1/movies", tags=["ratings"])


@router.post("/{movie_id}/ratings", response_model=SuccessResponse[RatingCreatedData], status_code=201)
def add_rating(movie_id: int, body: RatingCreate, db: Session = Depends(get_db)):
    movies_repo = MoviesRepository(db)
    ratings_repo = RatingsRepository(db)
    service = RatingsService(movies_repo, ratings_repo)
    data = service.add_rating(movie_id=movie_id, score=body.score)
    return {"status": "success", "data": data}
