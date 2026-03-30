
from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional
from datetime import datetime

class MemberCreate(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    is_active: Optional[bool] = True

class MemberUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = None

class MemberResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: Optional[str] = None
    membership_date: datetime
    is_active: bool

    model_config = ConfigDict(from_attributes=True)