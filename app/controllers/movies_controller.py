from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.exceptions.responses import failure
from app.repositories.movies_repository import MoviesRepository
from app.schemas.common import SuccessResponse
from app.schemas.movie import MovieDetailData, MoviesListData
from app.services.movies_service import MoviesService

router = APIRouter(prefix="/api/v1/movies", tags=["movies"])


@router.get("/", response_model=SuccessResponse[MoviesListData])
def list_movies(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    title: Optional[str] = Query(None),
    release_year: Optional[str] = Query(None),
    genre: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    ry: int | None = None
    if release_year is not None:
        try:
            ry = int(release_year)
        except ValueError as e:
            raise failure(422, "Invalid release_year") from e

    repo = MoviesRepository(db)
    service = MoviesService(repo)
    data = service.list_movies(page=page, page_size=page_size, title=title, release_year=ry, genre=genre)
    return {"status": "success", "data": data}


@router.get("/{movie_id}", response_model=SuccessResponse[MovieDetailData])
def get_movie_detail(movie_id: int, db: Session = Depends(get_db)):
    repo = MoviesRepository(db)
    service = MoviesService(repo)
    data = service.get_movie_detail(movie_id=movie_id)
    return {"status": "success", "data": data}
