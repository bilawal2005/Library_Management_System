"""Borrow record schemas."""

from datetime import datetime
from typing import Literal, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class BorrowRecordCreate(BaseModel):
    """Borrow record creation schema."""

    book_id: UUID
    member_id: UUID


class BorrowRecordResponse(BaseModel):
    """Borrow record response schema."""

    id: UUID
    book_id: UUID
    member_id: UUID
    borrow_date: datetime
    due_date: datetime
    return_date: Optional[datetime] = None
    status: Literal["borrowed", "returned", "overdue"]

    model_config = ConfigDict(from_attributes=True)
