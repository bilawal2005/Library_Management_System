
from pydantic import BaseModel,ConfigDict,Field
from typing import Optional, Dict
from datetime import datetime,timezone
from beanie import PydanticObjectId

class NotificationCreate(BaseModel):
    member_id: int
    notification_type: str
    title: str
    message: str
    metadata: Optional[Dict] = None
    is_read: bool = False
    created_at: Optional[datetime] = Field(default_factory=lambda: datetime.now(timezone.utc))

class NotificationResponse(BaseModel):
    id: PydanticObjectId
    member_id: int
    notification_type: str
    title: str
    message: str
    metadata: Optional[Dict] = Field(default_factory=dict)
    is_read: bool
    created_at: datetime

    model_config=ConfigDict(from_attributes=True)