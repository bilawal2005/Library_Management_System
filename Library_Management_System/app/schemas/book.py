from datetime import datetime
from typing import Annotated, Optional
from uuid import UUID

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
    title: str
    isbn: ISBN_TYPE
    author_id: UUID
    category_id: UUID
    published_year: Optional[int] = None
    copies_available: Optional[int] = Field(1, ge=0)


class BookUpdate(BaseModel):
    title: Optional[str] = None
    isbn: Optional[ISBN_TYPE] = None
    author_id: Optional[UUID] = None
    category_id: Optional[UUID] = None
    published_year: Optional[int] = None
    copies_available: Optional[int] = Field(None, ge=0)


class BookResponse(BaseModel):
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

class ListBooksRequest(BaseModel):
    author_id: Optional[UUID] = None
    category_id: Optional[UUID] = None
    pagination: PaginationConfig = Field(default_factory=PaginationConfig)

class SearchBooksRequest(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    isbn: Optional[str] = None
    pagination: PaginationConfig = Field(default_factory=PaginationConfig)