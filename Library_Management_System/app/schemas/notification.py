
from pydantic import BaseModel,ConfigDict
from typing import Optional, Dict
from datetime import datetime
from beanie import PydanticObjectId

class NotificationCreate(BaseModel):
    member_id: int
    type: str
    title: str
    message: str
    metadata: Optional[Dict] = None
    is_read: bool = False
    created_at: Optional[datetime] = datetime.now()

class NotificationResponse(BaseModel):
    id: PydanticObjectId
    member_id: int
    type: str
    title: str
    message: str
    metadata: Optional[Dict] = {}
    is_read: bool
    created_at: datetime

    model_config=ConfigDict(from_attributes=True)