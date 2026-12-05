"""Entry point of the help desk API."""

from fastapi import FastAPI

app = FastAPI(
    title="Help Desk API",
    description="Support ticket system with AI-assisted classification.",
    version="0.1.0",
)


@app.get("/")
def read_root():
    """Confirm that the API is running."""
    return {"message": "Help Desk API is running"}
