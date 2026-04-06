import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Settings:
    # PostgreSQL
    POSTGRES_DB_URL: str = os.getenv(
        "POSTGRES_DB_URL", "postgresql://user:password@localhost/library_db"
    )

    # MongoDB
    MONGO_DB_URL: str = os.getenv("MONGO_DB_URL", "mongodb://localhost:27017")
    MONGO_DB_NAME: str = os.getenv("MONGO_DB_NAME", "library_db")

    # FastAPI
    APP_TITLE: str = "Library Management System"
    APP_DESCRIPTION: str = (
        "API for managing books, authors, members, and borrow records in the library"
    )
    APP_VERSION: str = "1.0.0"


# Instantiate settings
settings = Settings()
