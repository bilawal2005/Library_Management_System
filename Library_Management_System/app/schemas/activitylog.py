"""Activity log schemas."""

from datetime import datetime
from typing import Dict, Optional
from uuid import UUID

from beanie import PydanticObjectId
from fastapi import Depends
from pydantic import BaseModel, ConfigDict, Field

from app.constant import PaginationConfig


class ActivityLogResponse(BaseModel):
    """Activity log response schema."""

    id: PydanticObjectId
    action: str
    entity_type: str
    entity_id: UUID
    member_id: UUID
    details: Optional[Dict] = Field(default_factory=dict)
    ip_address: Optional[str] = None
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)


class ActivityLogRequest:
    """Activity log request schema."""

    def __init__(
        self,
        action: str | None = None,
        entity_type: str | None = None,
        entity_id: UUID | None = None,
        member_id: UUID | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
        pagination: PaginationConfig = Depends(),
    ):
        self.action = action
        self.entity_type = entity_type
        self.entity_id = entity_id
        self.member_id = member_id
        self.start_date = start_date
        self.end_date = end_date
        self.pagination = pagination


class MemberActivityLogRequest:
    """Member activity log request schema."""

    def __init__(
        self,
        member_id: UUID,
        pagination: PaginationConfig = Depends(),
    ):
        self.member_id = member_id
        self.pagination = pagination


class BookActivityLogRequest:
    """Book activity log request schema."""

    def __init__(
        self,
        book_id: UUID,
        pagination: PaginationConfig = Depends(),
    ):
        self.book_id = book_id
        self.pagination = pagination
