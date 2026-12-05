"""Routes for ticket categories."""

from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Category
from app.schemas import CategoryResponse

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=list[CategoryResponse])
def list_categories(db: Annotated[Session, Depends(get_db)]):
    """Return all categories ordered by id."""
    query = select(Category).order_by(Category.id)
    return db.scalars(query).all()
