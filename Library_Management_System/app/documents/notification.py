
from beanie import Document
from typing import Optional,Dict
from datetime import datetime,timezone
from pydantic import Field

class Notification(Document):

    member_id:int
    notification_type:str=Field(...,alias="type")
    title:str
    message:str
    metadata:Optional[Dict]=None
    is_read:bool=False
    created_at:datetime=Field(default_factory=lambda:datetime.now(timezone.utc))
    class Settings:
        name="notifications"
        indexes=[
            "member_id",
            "is_read",
            "created_at"
        ]