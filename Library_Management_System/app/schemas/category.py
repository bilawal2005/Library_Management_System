"""Category schemas."""

from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class CategoryCreate(BaseModel):
    """Category creation schema."""

    name: str
    description: Optional[str] = None


class CategoryResponse(BaseModel):
    """Category response schema."""

    id: UUID
    name: str
    description: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
