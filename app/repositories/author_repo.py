"""Author repository module."""

from typing import List, Optional
from uuid import UUID

from fastapi import Depends
from pydantic import EmailStr
from sqlalchemy.orm import Session

from app.constant import PaginationConfig
from app.dependencies.database import get_db
from app.exception import AppException
from app.models.author import Author
from app.repositories.book_repo import BookRepository
from app.schemas.author import AuthorResponse
from app.utils.logger import log_action
from app.utils.tracing import traced_class

@traced_class
class AuthorRepository:
    """Repository for managing author database operations."""

    def __init__(self, db: Session = Depends(get_db)):
        """Initialize the AuthorRepository with a database session."""
        self.db = db

    def get_author_by_email(self, email: EmailStr) -> Optional[Author]:
        """Retrieve an author by email address."""
        return self.db.query(Author).filter(Author.email == email).first()

    def create_author_service(self, data: dict) -> Author:
        """Create a new author in the database."""
        author = Author(**data)
        self.db.add(author)
        self.db.flush()
        return author

    def get_authors(self, skip: int, limit: int) -> List[Author]:
        """Retrieve a paginated list of authors."""
        return self.db.query(Author).offset(skip).limit(limit).all()

    def get_author_by_id(self, author_id: UUID) -> Optional[Author]:
        """Retrieve an author by ID."""
        return self.db.query(Author).filter(Author.id == author_id).first()

    def update_author(self, author: Author, data: dict) -> Author:
        """Update an existing author with new data."""
        for key, value in data.items():
            setattr(author, key, value)
        self.db.flush()
        return author

    def delete_author(self, author: Author):
        """Delete an author from the database."""
        self.db.delete(author)
        self.db.flush()

    def list_authors(
        self, pagination: PaginationConfig
    ) -> List[AuthorResponse]:
        """List all authors with pagination and error handling."""
        try:
            authors = self.get_authors(
                skip=pagination.skip, limit=pagination.limit
            )
            return [
                AuthorResponse.model_validate(author) for author in authors
            ]
        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while fetching authors", status_code=500
            )

    def get_author(self, author_id: UUID) -> AuthorResponse:
        """Get author by ID with error handling."""
        try:
            author = self.get_author_by_id(author_id)
            if not author:
                raise AppException("Author not found", status_code=404)
            return AuthorResponse.model_validate(author)
        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while fetching author", status_code=500
            )

    async def create_author(self, author_data) -> AuthorResponse:
        """Create a new author with duplicate email check and logging."""
        try:
            existing = self.get_author_by_email(author_data.email)
            if existing:
                raise AppException("Email already exists", status_code=409)

            new_author = self.create_author_service(author_data.model_dump())

            await log_action(
                action="CREATE",
                entity_type="AUTHOR",
                entity_id=new_author.id,
                details={"name": new_author.name},
            )

            return AuthorResponse.model_validate(new_author)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while creating author", status_code=500
            )

    async def update_author_by_id(
        self, author_id: UUID, data
    ) -> AuthorResponse:
        """Update an author by ID with validation and logging."""
        try:
            author = self.get_author_by_id(author_id)
            if not author:
                raise AppException("Author not found", status_code=404)

            updated = self.update_author(
                author, data.model_dump(exclude_unset=True)
            )

            await log_action(
                action="UPDATE",
                entity_type="AUTHOR",
                entity_id=author.id,
                details={
                    "updated_fields": list(
                        data.model_dump(exclude_unset=True).keys()
                    )
                },
            )

            return AuthorResponse.model_validate(updated)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while updating author", status_code=500
            )

    async def delete_author_by_id(self, author_id: UUID) -> dict:
        """Delete an author by ID with validation and logging."""
        try:
            author = self.get_author_by_id(author_id)
            if not author:
                raise AppException("Author not found", status_code=404)

            book_repo = BookRepository(self.db)
            book_count = book_repo.count_book_by_author_id(author_id)

            if book_count > 0:
                raise AppException(
                    f"Author cannot be deleted: {book_count} "
                    "book(s) reference this author.",
                    status_code=409,
                )

            self.delete_author(author)

            await log_action(
                action="DELETE",
                entity_type="AUTHOR",
                entity_id=author_id,
                details={"message": "Author deleted"},
            )

            return {"detail": "Author deleted successfully"}

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while deleting author", status_code=500
            )
