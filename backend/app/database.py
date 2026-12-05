"""Database connection."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings

# The engine manages the connections to PostgreSQL.
engine = create_engine(settings.database_url, pool_pre_ping=True)

# A session is one "conversation" with the database.
SessionLocal = sessionmaker(bind=engine)


def get_db():
    """Open a session for one request and always close it afterwards."""
    with SessionLocal() as db:
        yield db
