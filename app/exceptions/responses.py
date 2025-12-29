from fastapi import HTTPException


def failure(code: int, message: str) -> HTTPException:
    return HTTPException(
        status_code=code,
        detail={"status": "failure", "error": {"code": code, "message": message}},
    )
