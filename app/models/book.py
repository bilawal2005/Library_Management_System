"""Book model."""

import uuid

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Book(Base):
    """Book database model."""

    __tablename__ = "books"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        unique=True,
        nullable=False,
    )
    title = Column(String(200), nullable=False)
    isbn = Column(String(13), nullable=False, unique=True)
    author_id = Column(
        UUID(as_uuid=True), ForeignKey("authors.id"), nullable=False
    )
    category_id = Column(
        UUID(as_uuid=True), ForeignKey("categories.id"), nullable=False
    )

    published_year = Column(Integer)
    copies_available = Column(
        Integer, nullable=False, server_default=text("1")
    )
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    author = relationship("Author", back_populates="books")
    category = relationship("Category", back_populates="books")
