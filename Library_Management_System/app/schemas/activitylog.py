
from pydantic import BaseModel,ConfigDict
from typing import Optional, Dict
from datetime import datetime

class ActivityLogCreate(BaseModel):
    action: str
    entity_type: str
    entity_id: int
    member_id: int
    details: Optional[Dict] = {}
    ip_address: Optional[str] = None
    timestamp: Optional[datetime] = datetime.now()

class ActivityLogResponse(BaseModel):
    id: str
    action: str
    entity_type: str
    entity_id: int
    member_id: int
    details: Optional[Dict] = {}
    ip_address: Optional[str] = None
    timestamp: datetime

    model_config=ConfigDict(from_attributes=True)