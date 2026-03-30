
from fastapi import FastAPI
from app.api.v1.routers import router as apirouter
from app.mongodb import init_mongo

App=FastAPI(title="Library Management System")

App.include_router(apirouter,prefix="/api/v1")

@App.on_event("startup")
async def startup_event():
    await init_mongo()