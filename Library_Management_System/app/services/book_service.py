from typing import List, Optional

from sqlalchemy.orm import Session

from app.exception import AppException
from app.models.book import Book
from app.repositories.book_repo import (
    create_book,
    delete_book,
    get_book_by_id,
    get_book_by_isbn,
    get_books,
    search_books,
    update_book,
)
from app.schemas.book import BookCreate, BookUpdate
from app.services.notification_service import create_notification
from app.utils.logger import log_action


def list_books_service(
    skip: int,
    limit: int,
    db: Session,
    author_id: Optional[int] = None,
    category_id: Optional[int] = None,
) -> List[Book]:
    try:
        return get_books(skip, limit, db, author_id, category_id)
    except Exception:
        raise AppException("Something went wrong while fetching books", 500)


def get_book_service(db: Session, book_id: int) -> Book:
    try:
        book = get_book_by_id(db, book_id)
        if not book:
            raise AppException("Book not found", status_code=404)
        return book
    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while fetching book", 500)


async def create_book_service(db: Session, book: BookCreate) -> Book:
    try:
        existing = get_book_by_isbn(db, book.isbn)
        if existing:
            raise AppException("ISBN already exists", status_code=409)
        new_book = create_book(db, book.model_dump())
        try:
            await log_action(
                action="CREATE",
                entity_type="BOOK",
                entity_id=new_book.id,
                member_id=new_book.author_id,
                details={"title": new_book.title},
            )
        except Exception as e:
            raise AppException(f"Logging failed: {str(e)}", 500)
        try:
            await create_notification(
                member_id=new_book.author_id,
                notification_type="NEW_BOOK",
                title="New Book Added",
                message=f"New book '{new_book.title}' is available",
                metadata={"book_id": new_book.id},
                owner="lala",
            )
        except Exception as e:
            raise AppException(f"Notification failed: {str(e)}", 500)
        return new_book
    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while creating book", 500)


async def update_book_service(db: Session, book_id: int, book_data: BookUpdate) -> Book:
    try:
        db_book = get_book_by_id(db, book_id)
        if not db_book:
            raise AppException("Book not found", status_code=404)
        updated_book = update_book(
            db, db_book, book_data.model_dump(exclude_unset=True)
        )
        try:
            await log_action(
                action="UPDATE",
                entity_type="BOOK",
                entity_id=db_book.id,
                member_id=db_book.author_id,
                details={
                    "updated_fields": list(
                        book_data.model_dump(exclude_unset=True).keys()
                    )
                },
            )
        except Exception as e:
            raise AppException(f"Logging failed: {str(e)}", 500)
        return updated_book
    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while updating book", 500)


async def delete_book_service(db: Session, book_id: int) -> dict:
    try:
        db_book = get_book_by_id(db, book_id)
        if not db_book:
            raise AppException("Book not found", status_code=404)
        delete_book(db, db_book)
        try:
            await log_action(
                action="DELETE",
                entity_type="BOOK",
                entity_id=book_id,
                member_id=db_book.author_id,
                details={"message": "Book deleted"},
            )
        except Exception as e:
            raise AppException(f"Logging failed: {str(e)}", 500)

        return {"detail": "Book deleted successfully"}
    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while deleting book", 500)


def search_books_service(
    db: Session,
    skip: int,
    limit: int,
    title: Optional[str] = None,
    author: Optional[str] = None,
    isbn: Optional[str] = None,
) -> List[Book]:
    try:
        return search_books(db, skip, limit, title, author, isbn)
    except Exception:
        raise AppException("Something went wrong while searching books", 500)
