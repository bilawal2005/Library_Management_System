"""MongoDB initialization and connection management."""

from beanie import init_beanie
from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient

from app.config import settings
from app.documents.activity_log import ActivityLog
from app.documents.notification import Notification
from app.documents.review import Review


async def init_mongo(app: FastAPI):
    """Initialize MongoDB client and Beanie once during app startup."""
    app.state.mongo_client = AsyncIOMotorClient(settings.MONGO_DB_URL)
    db = app.state.mongo_client[settings.MONGO_DB_NAME]
    await init_beanie(
        database=db, document_models=[Review, ActivityLog, Notification]
    )


def close_mongo(app: FastAPI):
    """Close MongoDB client at app shutdown."""
    client = getattr(app.state, "mongo_client", None)

    if client:
        client.close()
