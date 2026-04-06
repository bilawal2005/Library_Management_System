from datetime import datetime, timezone
from typing import List

from sqlalchemy.orm import Session

from app.exception import AppException
from app.models.borrow_record import BorrowRecord
from app.repositories.borrow_repo import (
    create_borrow,
    get_active_member,
    get_book_for_update,
    get_borrow_by_id,
    get_borrow_records,
    get_overdue_books,
    return_borrow,
)
from app.schemas.borrow_record import BorrowRecordCreate
from app.utils.logger import log_action

from .notification_service import create_notification


def list_borrow_records_service(
    db: Session, skip: int, limit: int
) -> List[BorrowRecord]:
    try:
        return get_borrow_records(db, skip, limit)
    except Exception:
        raise AppException("Something went wrong while fetching borrow records", 500)


async def borrow_book_service(db: Session, borrow: BorrowRecordCreate) -> BorrowRecord:
    try:
        book = get_book_for_update(db, borrow.book_id)
        if not book:
            raise AppException("Book not found", status_code=404)

        if book.copies_available <= 0:
            raise AppException("No copies available for this book", status_code=400)

        member = get_active_member(db, borrow.member_id)
        if not member:
            raise AppException("Active Member not found", status_code=404)

        new_borrow = create_borrow(db, book, borrow.model_dump())

        try:
            await log_action(
                action="BORROW",
                entity_type="BOOK",
                entity_id=book.id,
                member_id=member.id,
                details={"borrow_id": new_borrow.id},
            )
        except Exception as e:
            raise AppException(f"Logging failed: {str(e)}", 500)

        try:
            await create_notification(
                member_id=member.id,
                notification_type="BORROW",
                title="Book Borrowed",
                message=f"You borrowed '{book.title}'",
                metadata={"book_id": book.id},
            )
        except Exception as e:
            raise AppException(f"Notification failed: {str(e)}", 500)

        return new_borrow

    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while borrowing book", 500)


async def return_book_service(db: Session, borrow_id: int) -> BorrowRecord:
    try:
        borrow_record = get_borrow_by_id(db, borrow_id)
        if not borrow_record:
            raise AppException("Borrow record not found", status_code=404)

        if borrow_record.status == "returned":
            raise AppException("Book already returned", status_code=400)

        book = get_book_for_update(db, borrow_record.book_id)
        if not book:
            raise AppException("Book not found", status_code=404)

        updated_borrow = return_borrow(db, borrow_record, book)

        try:
            await log_action(
                action="RETURN",
                entity_type="BOOK",
                entity_id=book.id,
                member_id=borrow_record.member_id,
                details={"borrow_id": borrow_record.id},
            )
        except Exception as e:
            raise AppException(f"Logging failed: {str(e)}", 500)

        try:
            await create_notification(
                member_id=borrow_record.member_id,
                notification_type="RETURN",
                title="Book Returned",
                message=f"You returned '{book.title}'",
                metadata={"book_id": book.id},
            )
        except Exception as e:
            raise AppException(f"Notification failed: {str(e)}", 500)

        return updated_borrow

    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while returning book", 500)


def get_overdue_books_service(db: Session) -> List[BorrowRecord]:
    try:
        now = datetime.now(timezone.utc)
        return get_overdue_books(db, now)
    except Exception:
        raise AppException("Something went wrong while fetching overdue books", 500)
