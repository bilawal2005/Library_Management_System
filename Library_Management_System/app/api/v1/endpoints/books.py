from typing import Optional

from fastapi import Depends, Query
from sqlalchemy.orm import Session

from app.constant import DEFAULT_LIMIT, DEFAULT_SKIP, MAX_LIMIT
from app.dependencies.database import get_db
from app.schemas.book import BookCreate, BookUpdate
from app.services.book_service import (
    create_book_service,
    delete_book_service,
    get_book_service,
    list_books_service,
    search_books_service,
    update_book_service,
)


def search_books(
    title: Optional[str] = None,
    author: Optional[str] = None,
    isbn: Optional[str] = None,
    skip: int = Query(DEFAULT_SKIP, ge=0, le=MAX_LIMIT),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT),
    db: Session = Depends(get_db),
):
    return search_books_service(db, skip, limit, title, author, isbn)


def list_books(
    author_id: Optional[int] = None,
    category_id: Optional[int] = None,
    db: Session = Depends(get_db),
    skip: int = Query(DEFAULT_SKIP, ge=0),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT),
):
    return list_books_service(skip, limit, db, author_id, category_id)


def get_book(book_id: int, db: Session = Depends(get_db)):
    return get_book_service(db, book_id)


async def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return await create_book_service(db, book)


async def update_book(book_id: int, book: BookUpdate, db: Session = Depends(get_db)):
    return await update_book_service(db, book_id, book)


async def delete_book(book_id: int, db: Session = Depends(get_db)):
    return await delete_book_service(db, book_id)
