
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from app.documents.review import Review
from app.documents.notification import Notification
from app.documents.activity_log import ActivityLog
import os
from dotenv import load_dotenv

load_dotenv()

database=os.getenv("MONGO_DB_URL")

mongo_client:AsyncIOMotorClient | None = None

async def init_mongo():
    global mongo_client
    mongo_client=AsyncIOMotorClient(database)
    db=mongo_client.library_db
    await  init_beanie(
        database=db,
        document_models=[Review,ActivityLog,Notification]
    )

def close_mongo():
    global mongo_client
    if mongo_client:
        mongo_client.close()