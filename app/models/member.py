"""Member model."""

import uuid

from sqlalchemy import Boolean, Column, DateTime, String, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Member(Base):
    """Member database model."""

    __tablename__ = "members"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        unique=True,
        nullable=False,
    )
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    phone = Column(String(15))
    membership_date = Column(
        DateTime, server_default=func.now(), nullable=False
    )
    is_active = Column(Boolean, server_default=text("true"), nullable=False)
    borrow_history = relationship("BorrowRecord", back_populates="member")
