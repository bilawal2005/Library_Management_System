"""Review schemas."""

from datetime import datetime
from typing import List, Optional
from uuid import UUID

from beanie import PydanticObjectId
from pydantic import BaseModel, ConfigDict, Field


class ReviewCreate(BaseModel):
    """Review creation schema."""

    member_id: UUID
    rating: float = Field(..., ge=0, le=5)
    review_text: str
    tag: Optional[List[str]] = Field(default_factory=list)


class ReviewUpdate(BaseModel):
    """Review update schema."""

    rating: Optional[float] = Field(None, ge=0, le=5)
    review_text: Optional[str] = None
    tag: Optional[List[str]] = None
    helpful_votes: Optional[int] = None


class ReviewResponse(BaseModel):
    """Review response schema."""

    id: PydanticObjectId
    book_id: UUID
    member_id: UUID
    rating: float
    review_text: str
    tag: Optional[List[str]] = Field(default_factory=list)
    helpful_votes: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ReviewStatsResponse(BaseModel):
    """Review stats response schema."""

    average_rating: float
    total_reviews: int
    helpful_votes: int

    model_config = ConfigDict(from_attributes=True)
