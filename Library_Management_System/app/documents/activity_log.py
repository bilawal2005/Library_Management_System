
from beanie import Document
from typing import Optional,Dict
from datetime import datetime

class ActivityLog(Document):

    action:str
    entity_type:str
    entity_id:int
    member_id:int
    details:Optional[Dict]=None
    ip_address:Optional[str]=None
    timestamp:datetime=datetime.now()
    class Settings:
        name="activity_logs"
        indexes=[
            "action",
            "member_id",
            "timestamp",
            [("entity_type",1),("entity_id",-1)]
        ]