from datetime import datetime
from typing import Dict, Optional

from beanie import PydanticObjectId
from pydantic import BaseModel, ConfigDict, Field


class ActivityLogResponse(BaseModel):
    id: PydanticObjectId
    action: str
    entity_type: str
    entity_id: int
    member_id: int
    details: Optional[Dict] = Field(default_factory=dict)
    ip_address: Optional[str] = None
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
