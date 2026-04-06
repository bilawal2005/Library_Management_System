from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.api.v1.routers import router as apirouter
from app.database import engine
from app.exception import AppException, app_exception_handler, generic_exception_handler
from app.mongodb import close_mongo, init_mongo


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown context."""
    await init_mongo()
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except SQLAlchemyError as e:
        raise RuntimeError(f"Postgres connection failed: {e}")
    try:
        yield
    finally:
        close_mongo()


app = FastAPI(
    title="Library Management System",
    description="API for managing books, authors, members, and borrow records in the library",
    lifespan=lifespan,
)

app.include_router(apirouter, prefix="/api/v1")

app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)
