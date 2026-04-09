from datetime import datetime, timezone
from uuid import UUID
from typing import List

from app.exception import AppException
from app.repositories.borrow_repo import BorrowRepository
from app.schemas.borrow_record import BorrowRecordCreate
from app.utils.logger import log_action
from app.services.notification_service import create_notification


def list_borrow_records_service(pagination) -> List:
    """List borrow records with pagination."""
    try:
        with BorrowRepository() as repo:
            return repo.get_borrow_records(
                skip=pagination.skip,
                limit=pagination.limit
            )
    except Exception:
        raise AppException(
            "Something went wrong while fetching borrow records",
            status_code=500
        )


async def borrow_book_service(borrow: BorrowRecordCreate):
    """Borrow a book."""
    try:
        with BorrowRepository() as repo:
            book = repo.get_book_for_update(borrow.book_id)
            if not book:
                raise AppException("Book not found", status_code=404)

            if book.copies_available <= 0:
                raise AppException(
                    "No copies available for this book",
                    status_code=400
                )

            member = repo.get_active_member(borrow.member_id)
            if not member:
                raise AppException(
                    "Active Member not found",
                    status_code=404
                )

            new_borrow = repo.create_borrow(
                book,
                borrow.model_dump()
            )

        await log_action(
            action="BORROW",
            entity_type="BOOK",
            entity_id=book.id,
            member_id=member.id,
            details={"borrow_id": new_borrow.id},
        )

        await create_notification(
            member_id=member.id,
            notification_type="BORROW",
            title="Book Borrowed",
            message=f"You borrowed '{book.title}'",
            metadata={"book_id": book.id},
        )

        return new_borrow

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while borrowing book",
            status_code=500
        )


async def return_book_service(borrow_id: UUID):
    """Return a borrowed book."""
    try:
        with BorrowRepository() as repo:
            borrow_record = repo.get_borrow_by_id(borrow_id)
            if not borrow_record:
                raise AppException(
                    "Borrow record not found",
                    status_code=404
                )

            if borrow_record.status == "returned":
                raise AppException(
                    "Book already returned",
                    status_code=400
                )

            book = repo.get_book_for_update(borrow_record.book_id)
            if not book:
                raise AppException("Book not found", status_code=404)

            updated_borrow = repo.return_borrow(
                borrow_record,
                book
            )

        await log_action(
            action="RETURN",
            entity_type="BOOK",
            entity_id=book.id,
            member_id=borrow_record.member_id,
            details={"borrow_id": borrow_record.id},
        )

        await create_notification(
            member_id=borrow_record.member_id,
            notification_type="RETURN",
            title="Book Returned",
            message=f"You returned '{book.title}'",
            metadata={"book_id": book.id},
        )

        return updated_borrow

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while returning book",
            status_code=500
        )


def get_overdue_books_service() -> List:
    """Get overdue books and mark them."""
    try:
        with BorrowRepository() as repo:
            now = datetime.now(timezone.utc)
            overdue_books = repo.get_overdue_books(now)
            repo.mark_books_overdue(overdue_books)
            return overdue_books

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while fetching overdue books",
            status_code=500
        )