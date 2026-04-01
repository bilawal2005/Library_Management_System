
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.v1.routers import router as apirouter
from app.mongodb import init_mongo,close_mongo
from app.exception import AppException,app_exception_handler,generic_exception_handler

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_mongo()
    try:
        yield
    finally:
        close_mongo()

App=FastAPI(
    title="Library Management System",
    description="API for managing books, authors, members, and borrow records in the library",
    lifespan=lifespan)

App.include_router(apirouter,prefix="/api/v1")

App.add_exception_handler(AppException,app_exception_handler)
App.add_exception_handler(Exception,generic_exception_handler)

