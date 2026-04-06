from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict


class BorrowRecordCreate(BaseModel):
    book_id: int
    member_id: int


class BorrowRecordResponse(BaseModel):
    id: int
    book_id: int
    member_id: int
    borrow_date: datetime
    due_date: datetime
    return_date: Optional[datetime] = None
    status: Literal["borrowed", "returned", "overdue"]

    model_config = ConfigDict(from_attributes=True)
