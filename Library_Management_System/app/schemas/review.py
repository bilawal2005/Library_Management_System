
from pydantic import BaseModel,ConfigDict
from typing import Optional, List
from datetime import datetime

class ReviewCreate(BaseModel):
    book_id: int
    member_id: int
    rating: float
    review_text: str
    tag: Optional[List[str]] = []
    helpful_votes: int = 0
    created_at: Optional[datetime] = datetime.now()
    updated_at: Optional[datetime] = datetime.now()

class ReviewUpdate(BaseModel):
    rating: Optional[float] = None
    review_text: Optional[str] = None
    tag: Optional[List[str]] = None
    helpful_votes: Optional[int] = None
    updated_at: Optional[datetime] = datetime.now()

class ReviewResponse(BaseModel):
    id: str 
    book_id: int
    member_id: int
    rating: float
    review_text: str
    tag: Optional[List[str]] = []
    helpful_votes: int
    created_at: datetime
    updated_at: datetime

    model_config=ConfigDict(from_attributes=True)