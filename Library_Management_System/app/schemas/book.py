
from pydantic import BaseModel, ConfigDict,Field,constr
from typing import Optional,Annotated
from datetime import datetime


ISBN_TYPE = Annotated[str, Field(..., pattern=r"^\d{8}-\d{4}$", description="Custom ISBN format: 8 digits, dash, 4 digits")]
class BookCreate(BaseModel):
    title : str
    isbn: ISBN_TYPE
    author_id : int
    category_id : int
    published_year : Optional[int] = None
    copies_available : Optional[int] = Field(1,ge=0)

class BookUpdate(BaseModel):
    title : Optional[str] = None
    isbn: Optional[ISBN_TYPE]
    author_id : Optional[int] = None
    category_id : Optional[int] = None
    published_year : Optional[int] = None
    copies_available : Optional[int] = Field(None,ge=0)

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