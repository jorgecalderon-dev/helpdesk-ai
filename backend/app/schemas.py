"""Shapes of the data that the API receives and returns."""

from pydantic import BaseModel, ConfigDict


class CategoryResponse(BaseModel):
    # Allows building the response from a database object.
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
