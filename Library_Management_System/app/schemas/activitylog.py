from datetime import datetime
from typing import Dict, Optional
from uuid import UUID

from beanie import PydanticObjectId
from pydantic import BaseModel, ConfigDict, Field
from app.constant import PaginationConfig

class ActivityLogResponse(BaseModel):
    id: PydanticObjectId
    action: str
    entity_type: str
    entity_id: UUID
    member_id: UUID
    details: Optional[Dict] = Field(default_factory=dict)
    ip_address: Optional[str] = None
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)

class ActivityLogRequest(BaseModel):
    action: Optional[str] = None
    entity_type: Optional[str] = None
    entity_id: Optional[UUID] = None
    member_id: Optional[UUID] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    pagination: PaginationConfig = Field(default_factory=PaginationConfig)


class MemberActivityLogRequest(BaseModel):
    member_id: UUID
    pagination: PaginationConfig = Field(default_factory=PaginationConfig)


class BookActivityLogRequest(BaseModel):
    book_id: UUID
    pagination: PaginationConfig = Field(default_factory=PaginationConfig)