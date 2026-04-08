from datetime import datetime, timezone
from typing import Dict, Optional

from beanie import Document
from pydantic import Field


class ActivityLog(Document):

    action: str
    entity_type: str
    entity_id: int
    member_id: int
    details: Optional[Dict] = None
    ip_address: Optional[str] = None
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    class Settings:
        name = "activity_logs"
        indexes = [
            "action",
            "member_id",
            "timestamp",
            [("entity_type", 1), ("entity_id", -1)],
        ]
