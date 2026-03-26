
from beanie import Document
from typing import Optional,Dict
from datetime import datetime

class Notification(Document):

    member_id:int
    type:str
    title:str
    message:str
    metadata:Optional[Dict]={}
    is_read:bool=False
    created_at:datetime=datetime.now()
    class Settings:
        name="notifications"
        indexes=[
            "member_id",
            "is_read",
            "created_at"
        ]