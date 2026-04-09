from datetime import datetime
from typing import Dict, Optional
from uuid import UUID

from beanie import PydanticObjectId
from pydantic import BaseModel, ConfigDict, Field


class NotificationCreate(BaseModel):
    member_id: UUID
    notification_type: str
    title: str
    message: str
    metadata: Optional[Dict] = None
    is_read: bool = False


class NotificationResponse(BaseModel):
    id: PydanticObjectId
    member_id: UUID
    notification_type: str
    title: str
    message: str
    metadata: Optional[Dict] = Field(default_factory=dict)
    is_read: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
