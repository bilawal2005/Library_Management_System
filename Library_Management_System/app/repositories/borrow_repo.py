from datetime import datetime, timedelta, timezone
from typing import List, Optional
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.models.book import Book
from app.models.borrow_record import BorrowRecord
from app.models.member import Member


class BorrowRepository:
    def __init__(self):
        self._gen = get_db()
        self.db: Session = next(self._gen)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        try:
            next(self._gen)
        except StopIteration:
            pass

    def get_borrow_records(self, skip: int, limit: int) -> List[BorrowRecord]:
        return self.db.query(BorrowRecord).offset(skip).limit(limit).all()

    def get_borrow_by_id(self, borrow_id: UUID) -> Optional[BorrowRecord]:
        return (
            self.db.query(BorrowRecord)
            .filter(BorrowRecord.id == borrow_id)
            .first()
        )

    def get_active_member(self, member_id: UUID) -> Optional[Member]:
        return (
            self.db.query(Member)
            .filter(Member.id == member_id, Member.is_active.is_(True))
            .first()
        )

    def get_book_for_update(self, book_id: UUID) -> Optional[Book]:
        result = self.db.execute(
            select(Book).where(Book.id == book_id).with_for_update()
        )
        return result.scalar_one_or_none()

    def create_borrow(self, book: Book, data: dict) -> BorrowRecord:
        borrow_date = datetime.now(timezone.utc)
        due_date = borrow_date + timedelta(days=15)

        borrow = BorrowRecord(
            **data,
            borrow_date=borrow_date,
            due_date=due_date,
            return_date=None
        )

        self.db.add(borrow)
        book.copies_available -= 1

        self.db.flush()

        return borrow

    def return_borrow(
        self,
        borrow: BorrowRecord,
        book: Book
    ) -> BorrowRecord:
        borrow.status = "returned"
        borrow.return_date = datetime.now(timezone.utc)

        book.copies_available += 1

        self.db.flush()

        return borrow

    def get_overdue_books(self, now: datetime) -> List[BorrowRecord]:
        return (
            self.db.query(BorrowRecord)
            .filter(
                BorrowRecord.due_date < now,
                BorrowRecord.status != "returned"
            )
            .all()
        )

    def mark_books_overdue(self, borrows: List[BorrowRecord]):
        for borrow in borrows:
            if borrow.status != "overdue":
                borrow.status = "overdue"
        self.db.flush()