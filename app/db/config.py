import os

DEFAULT_SQLITE_URL = "sqlite:///./movie_rating.db"


def get_database_url() -> str:
    return os.getenv("DATABASE_URL", DEFAULT_SQLITE_URL)
