
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from app.documents.review import Review
from app.documents.notification import Notification
from app.documents.activity_log import ActivityLog

async def init_mongo():
    client=AsyncIOMotorClient("mongodb://localhost:27017")
    db=client.library_db
    await  init_beanie(
        database=db,
        document_models=[Review,ActivityLog,Notification]
    )