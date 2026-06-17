"""Main FastAPI application entry point."""

import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.api.v1.routers import get_main_router
from app.config import settings
from app.database import engine
from app.exception import (
    AppException,
    app_exception_handler,
    generic_exception_handler,
)
from app.mongodb import close_mongo, init_mongo
from app.utils.tracing_setup import init_tracer
from app.utils.middleware import setup_middlewares
from app.utils.setup_logging import setup_logging

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown context."""
    await init_mongo(app)
    try:
        await asyncio.to_thread(check_postgres_connection)
    except SQLAlchemyError as e:
        raise RuntimeError(f"Postgres connection failed: {e}")
    try:
        yield
    finally:
        close_mongo(app)


def check_postgres_connection():
    """Synchronous Postgres check."""
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))


app = FastAPI(
    title=settings.APP_TITLE,
    description=settings.APP_DESCRIPTION,
    lifespan=lifespan,
)

setup_logging()
init_tracer(settings)
setup_middlewares(app)

app.include_router(get_main_router())

app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

