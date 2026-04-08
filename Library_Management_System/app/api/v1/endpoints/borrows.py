from fastapi import Depends, Query
from sqlalchemy.orm import Session

from app.constant import DEFAULT_LIMIT, DEFAULT_SKIP, MAX_LIMIT
from app.dependencies.database import get_db
from app.schemas.borrow_record import BorrowRecordCreate
from app.services.borrow_service import (
    borrow_book_service,
    get_overdue_books_service,
    list_borrow_records_service,
    return_book_service,
)


def list_borrow_records(
    db: Session = Depends(get_db),
    skip: int = Query(DEFAULT_SKIP, ge=1, le=MAX_LIMIT),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT),
):
    return list_borrow_records_service(db, skip, limit)


async def borrow_book(
    borrow: BorrowRecordCreate, db: Session = Depends(get_db)
):
    return await borrow_book_service(db, borrow)


async def return_book(borrow_id: int, db: Session = Depends(get_db)):
    return await return_book_service(db, borrow_id)


def get_overdue_books(db: Session = Depends(get_db)):
    return get_overdue_books_service(db)
