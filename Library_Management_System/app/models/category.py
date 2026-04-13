"""Category model."""

import uuid

from sqlalchemy import Column, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database import Base


class Category(Base):
    """Category database model."""

    __tablename__ = "categories"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        unique=True,
        nullable=False,
    )
    name = Column(String(50), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    books = relationship(
        "Book", back_populates="category", cascade="all, delete-orphan"
    )
