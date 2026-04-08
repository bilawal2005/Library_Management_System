from datetime import datetime
from typing import Optional
from .borrow_record import BorrowRecordResponse
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class MemberCreate(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None


class MemberUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = None


class MemberResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: Optional[str] = None
    membership_date: datetime
    is_active: bool
    borrow_history: Optional[list[BorrowRecordResponse]] = Field(
        default_factory=list
    )

    model_config = ConfigDict(from_attributes=True)
