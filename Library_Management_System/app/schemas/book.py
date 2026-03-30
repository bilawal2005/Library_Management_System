
from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class BookCreate(BaseModel):
    title : str
    isbn: str
    author_id : int
    category_id : int
    published_year : Optional[int] = None
    copies_available : Optional[int] = 1

class BookUpdate(BaseModel):
    title : Optional[str] = None
    isbn: Optional[str] = None
    author_id : Optional[int] = None
    category_id : Optional[int] = None
    published_year : Optional[int] = None
    copies_available : Optional[int] = None

class BookResponse(BaseModel):
    id : int
    title : str
    isbn : str
    author_id : int
    category_id : int
    published_year: Optional[int] = None
    copies_available: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)