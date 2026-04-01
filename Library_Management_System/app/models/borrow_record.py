

from sqlalchemy import Column, Integer, DateTime,ForeignKey,Enum
from sqlalchemy.sql import func
from app.database import Base

class BorrowRecord(Base):
    __tablename__ = "borrow_records"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id"),nullable=False)
    member_id = Column(Integer, ForeignKey("members.id"),nullable=False)
    borrow_date = Column(DateTime,nullable=False)
    due_date = Column(DateTime,nullable=False)
    return_date = Column(DateTime)
    status=Column(Enum("borrowed","returned","overdue",name="borrow_status"),nullable=False)