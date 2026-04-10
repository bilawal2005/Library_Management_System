from typing import List
from uuid import UUID

from app.exception import AppException
from app.repositories.book_repo import BookRepository
from app.schemas.book import (
    BookCreate,
    BookUpdate,
    ListBooksRequest,
    SearchBooksRequest,
)
from app.services.notification_service import create_notification
from app.utils.logger import log_action


def list_books_service(request: ListBooksRequest) -> List:
    """List books with optional filters and pagination."""
    try:
        with BookRepository() as repo:
            return repo.get_all(
                skip=request.pagination.skip,
                limit=request.pagination.limit,
                author_id=request.author_id,
                category_id=request.category_id,
            )
    except Exception:
        raise AppException(
            "Something went wrong while fetching books", status_code=500
        )


def get_book_service(book_id: UUID):
    """Retrieve a book by its ID."""
    try:
        with BookRepository() as repo:
            book = repo.get_by_id(book_id)
            if not book:
                raise AppException("Book not found", status_code=404)
            return book
    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while fetching book", status_code=500
        )


async def create_book_service(book: BookCreate):
    """Create a new book and trigger notifications."""
    try:
        with BookRepository() as repo:
            existing = repo.get_by_isbn(book.isbn)
            if existing:
                raise AppException("ISBN already exists", status_code=409)

            new_book = repo.create(book.model_dump())

        # Async actions outside DB block
        await log_action(
            action="CREATE",
            entity_type="BOOK",
            entity_id=new_book.id,
            member_id=new_book.author_id,
            details={"title": new_book.title},
        )

        await create_notification(
            member_id=new_book.author_id,
            notification_type="NEW_BOOK",
            title="New Book Added",
            message=f"New book '{new_book.title}' is available",
            metadata={"book_id": new_book.id},
        )

        return new_book

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while creating book", status_code=500
        )


async def update_book_service(book_id: UUID, book_data: BookUpdate):
    """Update an existing book."""
    try:
        with BookRepository() as repo:
            book = repo.get_by_id(book_id)
            if not book:
                raise AppException("Book not found", status_code=404)

            updated_book = repo.update(
                book, book_data.model_dump(exclude_unset=True)
            )

        await log_action(
            action="UPDATE",
            entity_type="BOOK",
            entity_id=book.id,
            member_id=book.author_id,
            details={
                "updated_fields": list(
                    book_data.model_dump(exclude_unset=True).keys()
                )
            },
        )

        return updated_book

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while updating book", status_code=500
        )


async def delete_book_service(book_id: UUID) -> dict:
    """Delete a book by ID."""
    try:
        with BookRepository() as repo:
            book = repo.get_by_id(book_id)
            if not book:
                raise AppException("Book not found", status_code=404)

            repo.delete(book)

        await log_action(
            action="DELETE",
            entity_type="BOOK",
            entity_id=book_id,
            member_id=book.author_id,
            details={"message": "Book deleted"},
        )

        return {"detail": "Book deleted successfully"}

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while deleting book", status_code=500
        )


def search_books_service(request: SearchBooksRequest) -> List:
    """Search books by title, author, or ISBN."""
    try:
        with BookRepository() as repo:
            return repo.search(
                skip=request.pagination.skip,
                limit=request.pagination.limit,
                title=request.title,
                author=request.author,
                isbn=request.isbn,
            )
    except Exception:
        raise AppException(
            "Something went wrong while searching books", status_code=500
        )
