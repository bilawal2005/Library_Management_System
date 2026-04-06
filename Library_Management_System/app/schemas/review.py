from datetime import datetime, timezone
from typing import List, Optional

from beanie import PydanticObjectId
from pydantic import BaseModel, ConfigDict, Field


class ReviewCreate(BaseModel):
    member_id: int
    rating: float = Field(..., ge=0, le=5)
    review_text: str
    tag: Optional[List[str]] = Field(default_factory=list)


class ReviewUpdate(BaseModel):
    rating: Optional[float] = Field(None, ge=0, le=5)
    review_text: Optional[str] = None
    tag: Optional[List[str]] = None
    helpful_votes: Optional[int] = None
    updated_at: Optional[datetime] = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class ReviewResponse(BaseModel):
    id: PydanticObjectId
    book_id: int
    member_id: int
    rating: float
    review_text: str
    tag: Optional[List[str]] = []
    helpful_votes: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
