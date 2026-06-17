"""Book repository module."""

from typing import List, Optional
from uuid import UUID

from fastapi import Depends
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.exception import AppException
from app.models.author import Author
from app.models.book import Book
from app.repositories.notification_repo import NotificationRepository
from app.schemas.book import (
    BookCreate,
    BookResponse,
    BookUpdate,
    ListBooksRequest,
    SearchBooksRequest,
)
from app.utils.logger import log_action
from app.utils.tracing import traced_class

@traced_class
class BookRepository:
    """
    Repository for managing book database operations.
    """

    def __init__(
        self,
        db: Session = Depends(get_db),
        notification_repo: NotificationRepository = Depends(),
    ):
        """
        Initialize the BookRepository with a database
        session and notification repository.
        """
        self.db = db
        self.notification_repo = notification_repo

    def get_by_id(self, book_id: UUID) -> Optional[Book]:
        """Retrieve a book by ID."""
        return self.db.query(Book).filter(Book.id == book_id).first()

    def get_by_isbn(self, isbn: str) -> Optional[Book]:
        """Retrieve a book by ISBN."""
        return self.db.query(Book).filter(Book.isbn == isbn).first()

    def count_book_by_author_id(self, author_id: UUID) -> int:
        """Count the number of books by a specific author."""
        return self.db.query(Book).filter(Book.author_id == author_id).count()

    def get_all(
        self,
        skip: int = 0,
        limit: int = 10,
        author_id: Optional[UUID] = None,
        category_id: Optional[UUID] = None,
    ) -> List[Book]:
        """Retrieve a paginated list of books with optional filters."""
        query = self.db.query(Book)

        if author_id:
            query = query.filter(Book.author_id == author_id)

        if category_id:
            query = query.filter(Book.category_id == category_id)

        return query.offset(skip).limit(limit).all()

    def create(self, data: dict) -> Book:
        """Create a new book in the database."""
        book = Book(**data)
        self.db.add(book)
        self.db.flush()
        return book

    def update(self, book: Book, data: dict) -> Book:
        """Update an existing book with new data."""
        for key, value in data.items():
            setattr(book, key, value)
        self.db.flush()
        return book

    def delete(self, book: Book):
        """Delete a book from the database."""
        self.db.delete(book)
        self.db.flush()

    def list_books(self, request: ListBooksRequest) -> List[BookResponse]:
        """List books with pagination and optional filters."""
        try:
            books = self.get_all(
                skip=request.pagination.skip,
                limit=request.pagination.limit,
                author_id=request.author_id,
                category_id=request.category_id,
            )
            return [BookResponse.model_validate(book) for book in books]
        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while fetching books",
                status_code=500,
            )

    def get_book(self, book_id: UUID) -> BookResponse:
        """Get book by ID with error handling."""
        try:
            book = self.get_by_id(book_id)
            if not book:
                raise AppException("Book not found", status_code=404)
            return BookResponse.model_validate(book)
        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while fetching book",
                status_code=500,
            )

    async def create_book(self, book: BookCreate) -> BookResponse:
        """
        Create a new book with duplicate
        ISBN check, logging, and notification.
        """
        try:
            existing = self.get_by_isbn(book.isbn)
            if existing:
                raise AppException("ISBN already exists", status_code=409)

            new_book = self.create(book.model_dump())

            await log_action(
                action="CREATE",
                entity_type="BOOK",
                entity_id=new_book.id,
                member_id=new_book.author_id,
                details={"title": new_book.title},
            )
            await self.notification_repo.create_notification(
                member_id=new_book.author_id,
                notification_type="NEW_BOOK",
                title="New Book Added",
                message=f"New book '{new_book.title}' is available",
                metadata={"book_id": new_book.id},
            )

            return BookResponse.model_validate(new_book)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while creating book",
                status_code=500,
            )

    async def update_book_by_id(
        self, book_id: UUID, book_data: BookUpdate
    ) -> BookResponse:
        """Update book by ID with logging."""
        try:
            book = self.get_by_id(book_id)
            if not book:
                raise AppException("Book not found", status_code=404)

            updated = self.update(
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

            return BookResponse.model_validate(updated)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while updating book",
                status_code=500,
            )

    async def delete_book_by_id(self, book_id: UUID) -> dict:
        """Delete book by ID with logging."""
        try:
            book = self.get_by_id(book_id)
            if not book:
                raise AppException("Book not found", status_code=404)

            self.delete(book)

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
                "Something went wrong while deleting book",
                status_code=500,
            )

    def search_books(self, request: SearchBooksRequest) -> List[BookResponse]:
        """Search books by title, author name, or ISBN."""
        try:
            query = self.db.query(Book)

            if request.title:
                query = query.filter(Book.title.ilike(f"%{request.title}%"))

            if request.author:
                query = query.join(Author).filter(
                    Author.name.ilike(f"%{request.author}%")
                )

            if request.isbn:
                query = query.filter(Book.isbn == request.isbn)

            books = (
                query.offset(request.pagination.skip)
                .limit(request.pagination.limit)
                .all()
            )
            return [BookResponse.model_validate(book) for book in books]

        except Exception:
            raise AppException(
                "Something went wrong while searching books",
                status_code=500,
            )
