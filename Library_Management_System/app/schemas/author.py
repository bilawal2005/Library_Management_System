from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr


class AuthorCreate(BaseModel):
    name: str
    email: EmailStr
    bio: Optional[str] = None


class AuthorUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    bio: Optional[str] = None


class AuthorResponse(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    bio: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
