from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient

from app.config import settings
from app.documents.activity_log import ActivityLog
from app.documents.notification import Notification
from app.documents.review import Review

mongo_client: AsyncIOMotorClient | None = None


async def init_mongo():
    global mongo_client
    mongo_client = AsyncIOMotorClient(settings.MONGO_DB_URL)
    db = mongo_client[settings.MONGO_DB_NAME]
    await init_beanie(database=db, document_models=[Review, ActivityLog, Notification])


def close_mongo():
    global mongo_client
    if mongo_client:
        mongo_client.close()
