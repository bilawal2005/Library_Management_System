"""Book schemas."""

from datetime import datetime
from typing import Annotated, Optional
from uuid import UUID

from fastapi import Depends
from pydantic import BaseModel, ConfigDict, Field

from app.constant import PaginationConfig

ISBN_TYPE = Annotated[
    str,
    Field(
        ...,
        pattern=r"^\d{13}$",
        description="Standard ISBN-13 format: 13 digits without dashes",
    ),
]


class BookCreate(BaseModel):
    """Book creation schema."""

    title: str
    isbn: ISBN_TYPE
    author_id: UUID
    category_id: UUID
    published_year: Optional[int] = None
    copies_available: Optional[int] = Field(1, ge=0)


class BookUpdate(BaseModel):
    """Book update schema."""

    title: Optional[str] = None
    isbn: Optional[ISBN_TYPE] = None
    author_id: Optional[UUID] = None
    category_id: Optional[UUID] = None
    published_year: Optional[int] = None
    copies_available: Optional[int] = Field(None, ge=0)


class BookResponse(BaseModel):
    """Book response schema."""

    id: UUID
    title: str
    isbn: str
    author_id: UUID
    category_id: UUID
    published_year: Optional[int] = None
    copies_available: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ListBooksRequest:
    """List books request schema."""

    def __init__(
        self,
        author_id: UUID | None = None,
        category_id: UUID | None = None,
        pagination: PaginationConfig = Depends(),
    ):
        self.author_id = author_id
        self.category_id = category_id
        self.pagination = pagination


class SearchBooksRequest:
    """Search books request schema."""

    def __init__(
        self,
        title: str | None = None,
        author: str | None = None,
        isbn: str | None = None,
        pagination: PaginationConfig = Depends(),
    ):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.pagination = pagination
