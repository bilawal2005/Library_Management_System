"""Review document model."""

from datetime import datetime, timezone
from typing import Optional
from uuid import UUID

from beanie import Document
from pydantic import Field


class Review(Document):
    """Review document for book reviews."""

    book_id: UUID
    member_id: UUID
    rating: float = Field(..., ge=0, le=5)
    review_text: str
    tag: Optional[list[str]] = Field(default_factory=list)
    helpful_votes: int = 0
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    class Settings:
        """Beanie settings for Review collection."""

        name = "reviews"
        indexes = [
            "book_id",
            "member_id",
            [("book_id", 1), ("created_at", -1)],
        ]
