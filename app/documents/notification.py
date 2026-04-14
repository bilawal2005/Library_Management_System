"""Notification document model."""

from datetime import datetime, timezone
from typing import Dict, Optional
from uuid import UUID

from beanie import Document
from pydantic import Field


class Notification(Document):
    """Notification document for user notifications."""

    member_id: UUID
    notification_type: str
    title: str
    message: str
    metadata: Optional[Dict] = None
    is_read: bool = False
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    class Settings:
        """Beanie settings for Notification collection."""

        name = "notifications"
        indexes = ["member_id", "is_read", "created_at"]
