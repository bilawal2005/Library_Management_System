
from pydantic import BaseModel, EmailStr,ConfigDict
from typing import Optional
from datetime import datetime


class AuthorCreate(BaseModel):
    name: str
    email: EmailStr
    bio: Optional[str] = None

class AuthorUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    bio: Optional[str] = None

class AuthorResponse(AuthorCreate):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config=ConfigDict(from_attribute=True)