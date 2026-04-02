
from beanie import Document
from typing import Optional,List
from datetime import datetime,timezone
from pydantic import Field

class Review(Document):

    book_id:int
    member_id:int
    rating : float=Field(...,ge=0,le=5)
    review_text:str
    tag:Optional[List[str]]=Field(default_factory=list)
    helpful_votes:int=0
    created_at:datetime=Field(default_factory=lambda:datetime.now(timezone.utc))
    updated_at:datetime=Field(default_factory=lambda:datetime.now(timezone.utc))
    class Settings:
        name="reviews"
        indexes=[
            "book_id",
            "member_id",
            [("book_id",1),("created_at",-1)]
        ]