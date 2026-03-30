
from beanie import Document
from typing import Optional,List
from datetime import datetime

class Review(Document):

    book_id:int
    member_id:int
    rating : float
    review_text:str
    tag:Optional[List[str]]=[]
    helpful_votes:int=0
    created_at:datetime=datetime.now()
    updated_at:datetime=datetime.now()
    class Settings:
        name="reviews"
        indexes=[
            "book_id",
            "member_id",
            [("book_id",1),("created_at",-1)]
        ]