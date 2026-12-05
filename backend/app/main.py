"""Entry point of the help desk API."""

import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import OperationalError

from app.routers import categories

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Help Desk API",
    description="Support ticket system with AI-assisted classification.",
    version="0.1.0",
)
app.include_router(categories.router)


@app.exception_handler(OperationalError)
def handle_database_error(request: Request, error: OperationalError):
    """Return a clear message when the database cannot be reached."""
    logger.error("Database error: %s", error)
    return JSONResponse(
        status_code=503,
        content={"detail": "Database is not available"},
    )


@app.get("/")
def read_root():
    """Confirm that the API is running."""
    return {"message": "Help Desk API is running"}
