"""Borrow record repository module."""

from datetime import datetime, timedelta, timezone
from typing import List, Optional
from uuid import UUID

from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.constant import PaginationConfig
from app.dependencies.database import get_db
from app.exception import AppException
from app.models.book import Book
from app.models.borrow_record import BorrowRecord
from app.models.member import Member
from app.repositories.notification_repo import NotificationRepository
from app.schemas.borrow_record import BorrowRecordResponse
from app.utils.logger import log_action
from app.utils.tracing import traced_class

@traced_class
class BorrowRepository:
    """Repository for managing borrow record database operations."""

    def __init__(
        self,
        db: Session = Depends(get_db),
        notification_repo: NotificationRepository = Depends(),
    ):
        """
        Initialize the BorrowRepository with a database
        session and notification repository.
        """
        self.db = db
        self.notification_repo = notification_repo

    def get_borrow_records(self, skip: int, limit: int) -> List[BorrowRecord]:
        """Retrieve a paginated list of borrow records."""
        return self.db.query(BorrowRecord).offset(skip).limit(limit).all()

    def get_borrow_by_id(self, borrow_id: UUID) -> Optional[BorrowRecord]:
        """Retrieve a borrow record by ID."""
        return (
            self.db.query(BorrowRecord)
            .filter(BorrowRecord.id == borrow_id)
            .first()
        )

    def get_active_member(self, member_id: UUID) -> Optional[Member]:
        """Retrieve an active member by ID."""
        return (
            self.db.query(Member)
            .filter(Member.id == member_id, Member.is_active.is_(True))
            .first()
        )

    def get_book_for_update(self, book_id: UUID) -> Optional[Book]:
        """Retrieve a book with row-level lock for update."""
        result = self.db.execute(
            select(Book).where(Book.id == book_id).with_for_update()
        )
        return result.scalar_one_or_none()

    def create_borrow(self, book: Book, data: dict) -> BorrowRecord:
        """Create a new borrow record and decrement book copies available."""
        borrow_date = datetime.now(timezone.utc)
        due_date = borrow_date + timedelta(days=15)

        borrow = BorrowRecord(
            **data,
            borrow_date=borrow_date,
            due_date=due_date,
            return_date=None,
            status="borrowed",
        )

        self.db.add(borrow)
        book.copies_available -= 1
        self.db.flush()

        return borrow

    def return_borrow(self, borrow: BorrowRecord, book: Book) -> BorrowRecord:
        """
        Mark a borrow record as returned
        and increment book copies available.
        """
        borrow.status = "returned"
        borrow.return_date = datetime.now(timezone.utc)

        book.copies_available += 1
        self.db.flush()

        return borrow

    def get_overdue_books_service(self, now: datetime) -> List:
        """Retrieve borrow records that are overdue."""
        return (
            self.db.query(BorrowRecord)
            .filter(
                BorrowRecord.due_date < now, BorrowRecord.status != "returned"
            )
            .all()
        )

    def mark_books_overdue(self, borrows: List[BorrowRecord]):
        """Mark a list of borrow records as overdue."""
        for borrow in borrows:
            if borrow.status != "overdue":
                borrow.status = "overdue"
        self.db.flush()

    def list_borrow_records(
        self, pagination: PaginationConfig
    ) -> List[BorrowRecordResponse]:
        """List borrow records with pagination."""
        try:
            records = self.get_borrow_records(
                skip=pagination.skip,
                limit=pagination.limit,
            )
            return [
                BorrowRecordResponse.model_validate(record)
                for record in records
            ]
        except Exception:
            raise AppException(
                "Something went wrong while fetching borrow records",
                status_code=500,
            )

    async def borrow_book(self, borrow) -> BorrowRecordResponse:
        """Borrow a book with validation, logging, and notifications."""
        try:
            book = self.get_book_for_update(borrow.book_id)
            if not book:
                raise AppException("Book not found", status_code=404)

            if book.copies_available <= 0:
                raise AppException(
                    "No copies available for this book", status_code=400
                )

            member = self.get_active_member(borrow.member_id)
            if not member:
                raise AppException("Active Member not found", status_code=404)

            new_borrow = self.create_borrow(book, borrow.model_dump())

            await log_action(
                action="BORROW",
                entity_type="BOOK",
                entity_id=book.id,
                member_id=member.id,
                details={"borrow_id": new_borrow.id},
            )
            await self.notification_repo.create_notification(
                member_id=member.id,
                notification_type="BORROW",
                title="Book Borrowed",
                message=f"You borrowed '{book.title}'",
                metadata={"book_id": book.id},
            )

            return BorrowRecordResponse.model_validate(new_borrow)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while borrowing book",
                status_code=500,
            )

    async def return_book(self, borrow_id: UUID) -> BorrowRecordResponse:
        """
        Return a borrowed book with validation,
        logging, and notifications.
        """
        try:
            borrow_record = self.get_borrow_by_id(borrow_id)
            if not borrow_record:
                raise AppException("Borrow record not found", status_code=404)

            if borrow_record.status == "returned":
                raise AppException("Book already returned", status_code=400)

            book = self.get_book_for_update(borrow_record.book_id)
            if not book:
                raise AppException("Book not found", status_code=404)

            updated = self.return_borrow(borrow_record, book)

            await log_action(
                action="RETURN",
                entity_type="BOOK",
                entity_id=book.id,
                member_id=borrow_record.member_id,
                details={"borrow_id": borrow_record.id},
            )
            await self.notification_repo.create_notification(
                member_id=borrow_record.member_id,
                notification_type="RETURN",
                title="Book Returned",
                message=f"You returned '{book.title}'",
                metadata={"book_id": book.id},
            )

            return BorrowRecordResponse.model_validate(updated)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while returning book",
                status_code=500,
            )

    def get_overdue_books(self) -> List[BorrowRecordResponse]:
        """Get all overdue books and mark them as overdue."""
        try:
            now = datetime.now(timezone.utc)
            overdue = self.get_overdue_books_service(now)
            self.mark_books_overdue(overdue)
            return [
                BorrowRecordResponse.model_validate(record)
                for record in overdue
            ]

        except Exception:
            raise AppException(
                "Something went wrong while fetching overdue books",
                status_code=500,
            )
