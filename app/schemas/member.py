"""Member schemas."""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.schemas.borrow_record import BorrowRecordResponse


class MemberCreate(BaseModel):
    """Member creation schema."""

    name: str
    email: EmailStr
    phone: Optional[str] = None


class MemberUpdate(BaseModel):
    """Member update schema."""

    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = None


class MemberResponse(BaseModel):
    """Member response schema."""

    id: UUID
    name: str
    email: EmailStr
    phone: Optional[str] = None
    membership_date: datetime
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class MemberDetailResponse(MemberResponse):
    """Member detail response schema."""

    borrow_history: list[BorrowRecordResponse] = Field(default_factory=list)
