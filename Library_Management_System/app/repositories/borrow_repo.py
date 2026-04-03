from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import List, Optional
from datetime import datetime, timezone, timedelta
from sqlalchemy.exc import SQLAlchemyError

from app.models.borrow_record import BorrowRecord
from app.models.book import Book
from app.models.member import Member
from app.exception import AppException


def get_borrow_records(db: Session, skip: int, limit: int) -> List[BorrowRecord]:
    try:
        return db.query(BorrowRecord).offset(skip).limit(limit).all()
    except SQLAlchemyError:
        raise AppException("Database error while fetching borrow records", 500)


def get_borrow_by_id(db: Session, borrow_id: int) -> Optional[BorrowRecord]:
    try:
        return db.query(BorrowRecord).filter(BorrowRecord.id == borrow_id).first()
    except SQLAlchemyError:
        raise AppException("Database error while fetching borrow record by id", 500)


def get_active_member(db: Session, member_id: int) -> Optional[Member]:
    try:
        return db.query(Member).filter(
            Member.id == member_id,
            Member.is_active == True
        ).first()
    except SQLAlchemyError:
        raise AppException("Database error while fetching active member", 500)


def get_book_for_update(db: Session, book_id: int) -> Optional[Book]:
    try:
        result = db.execute(
            select(Book).where(Book.id == book_id).with_for_update()
        )
        return result.scalar_one_or_none()
    except SQLAlchemyError:
        raise AppException("Database error while locking book", 500)


def create_borrow(db: Session, book: Book, data: dict) -> BorrowRecord:
    try:
        borrow_date = datetime.now(timezone.utc)
        due_date = borrow_date + timedelta(days=15)

        borrow = BorrowRecord(
            **data,
            borrow_date=borrow_date,
            due_date=due_date,
            return_date=None
        )

        db.add(borrow)
        book.copies_available -= 1

        db.flush()
        db.refresh(borrow)
        db.refresh(book)
        db.commit()

        return borrow

    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while creating borrow record", 500)


def return_borrow(db: Session, borrow: BorrowRecord, book: Book) -> BorrowRecord:
    try:
        borrow.status = "returned"
        borrow.return_date = datetime.now(timezone.utc)

        book.copies_available += 1

        db.flush()
        db.refresh(borrow)
        db.refresh(book)
        db.commit()

        return borrow

    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while returning book", 500)


def get_overdue_books(db: Session, now: datetime) -> List[BorrowRecord]:
    try:
        overdue_books = db.query(BorrowRecord).filter(
            BorrowRecord.due_date < now,
            BorrowRecord.status != "returned"
        ).all()

        for borrow in overdue_books:
            if borrow.status != "overdue":
                borrow.status = "overdue"

        db.commit()
        return overdue_books

    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while fetching overdue books", 500)