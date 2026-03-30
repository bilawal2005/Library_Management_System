
from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
from typing import Literal


class BorrowRecordCreate(BaseModel):
    book_id: int
    member_id: int
    borrow_date: datetime
    due_date: datetime
    return_date: Optional[datetime] = None
    status: Literal["borrowed", "returned", "overdue"] = "borrowed"

class BorrowRecordUpdate(BaseModel):
    book_id: Optional[int] = None
    member_id: Optional[int] = None
    borrow_date: Optional[datetime] = None
    due_date: Optional[datetime] = None
    return_date: Optional[datetime] = None
    status: Optional[Literal["borrowed", "returned", "overdue"]] = None

class BorrowRecordResponse(BaseModel):
    id: int
    book_id: int
    member_id: int
    borrow_date: datetime
    due_date: datetime
    return_date: Optional[datetime] = None
    status: Literal["borrowed", "returned", "overdue"]

    model_config = ConfigDict(from_attributes=True) 