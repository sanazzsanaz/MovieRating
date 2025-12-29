# Movie Rating System (Phase 1) - User 1 (4 APIs)

This bundle implements 4 APIs in layered architecture (Controller + Service + Repository):

1) GET `/api/v1/movies` (pagination + filters: title, release_year, genre)
2) GET `/api/v1/movies/{movie_id}` (movie details)
3) POST `/api/v1/movies/{movie_id}/ratings` (create rating 1..10)

> Note: API #1 covers both User Story 1 (pagination list) and User Story 2 (filtering).

## Run

```bash
poetry install
copy .env.example .env   # Windows CMD
poetry run uvicorn app.main:app --reload
```

Swagger:
- http://127.0.0.1:8000/docs
