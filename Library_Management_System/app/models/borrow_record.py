"""Borrow record model."""

import uuid

from sqlalchemy import Column, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database import Base


class BorrowRecord(Base):
    """Borrow record database model."""

    __tablename__ = "borrow_records"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        unique=True,
        nullable=False,
    )
    book_id = Column(
        UUID(as_uuid=True), ForeignKey("books.id"), nullable=False
    )
    member_id = Column(
        UUID(as_uuid=True), ForeignKey("members.id"), nullable=False
    )
    borrow_date = Column(DateTime, nullable=False)
    due_date = Column(DateTime, nullable=False)
    return_date = Column(DateTime)
    status = Column(
        Enum("borrowed", "returned", "overdue", name="borrow_status"),
        nullable=False,
    )
    member = relationship("Member", back_populates="borrow_history")
