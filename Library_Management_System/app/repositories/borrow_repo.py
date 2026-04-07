from datetime import datetime, timedelta, timezone
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.book import Book
from app.models.borrow_record import BorrowRecord
from app.models.member import Member


def get_borrow_records(db: Session, skip: int, limit: int) -> List[BorrowRecord]:
    return db.query(BorrowRecord).offset(skip).limit(limit).all()


def get_borrow_by_id(db: Session, borrow_id: int) -> Optional[BorrowRecord]:
    return db.query(BorrowRecord).filter(BorrowRecord.id == borrow_id).first()


def get_active_member(db: Session, member_id: int) -> Optional[Member]:
    return (
        db.query(Member)
        .filter(Member.id == member_id, Member.is_active.is_(True))
        .first()
    )


def get_book_for_update(db: Session, book_id: int) -> Optional[Book]:
    result = db.execute(select(Book).where(Book.id == book_id).with_for_update())
    return result.scalar_one_or_none()


def create_borrow(db: Session, book: Book, data: dict) -> BorrowRecord:
    borrow_date = datetime.now(timezone.utc)
    due_date = borrow_date + timedelta(days=15)
    borrow = BorrowRecord(
        **data, borrow_date=borrow_date, due_date=due_date, return_date=None
    )

    db.add(borrow)
    book.copies_available -= 1

    db.flush()
    db.refresh(borrow)
    db.refresh(book)

    return borrow


def return_borrow(db: Session, borrow: BorrowRecord, book: Book) -> BorrowRecord:
    borrow.status = "returned"
    borrow.return_date = datetime.now(timezone.utc)

    book.copies_available += 1

    db.flush()
    db.refresh(borrow)
    db.refresh(book)

    return borrow


def get_overdue_books(db: Session, now: datetime) -> List[BorrowRecord]:
    return (db.query(BorrowRecord).
        filter(BorrowRecord.due_date < now,
                BorrowRecord.status != "returned").all())


def mark_books_overdue(borrows: List[BorrowRecord]):
    for borrow in borrows:
        if borrow.status != "overdue":
            borrow.status = "overdue"
    # commit in at end of service 

