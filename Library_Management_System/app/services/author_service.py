from typing import List
from uuid import UUID

from app.exception import AppException
from app.repositories.author_repo import AuthorRepository
from app.repositories.book_repo import BookRepository
from app.schemas.author import AuthorCreate, AuthorUpdate
from app.constant import PaginationConfig
from app.utils.logger import log_action


def list_authors_service(pagination: PaginationConfig) -> List:
    """List authors with pagination."""
    try:
        with AuthorRepository() as repo:
            return repo.get_authors(
                skip=pagination.skip,
                limit=pagination.limit
            )
    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while fetching authors",
            status_code=500
        )


def get_author_service(author_id: UUID):
    """Get author by ID."""
    try:
        with AuthorRepository() as repo:
            author = repo.get_author_by_id(author_id)
            if not author:
                raise AppException("Author not found", status_code=404)
            return author
    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while fetching author",
            status_code=500
        )


async def create_author_service(author: AuthorCreate):
    """Create author."""
    try:
        with AuthorRepository() as repo:
            existing = repo.get_author_by_email(author.email)
            if existing:
                raise AppException("Email already exists", status_code=409)

            new_author = repo.create_author(author.model_dump())

        await log_action(
            action="CREATE",
            entity_type="AUTHOR",
            entity_id=new_author.id,
            details={"name": new_author.name},
        )

        return new_author

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while creating author",
            status_code=500
        )


async def update_author_service(author_id: UUID, data: AuthorUpdate):
    """Update author."""
    try:
        with AuthorRepository() as repo:
            author = repo.get_author_by_id(author_id)
            if not author:
                raise AppException("Author not found", status_code=404)

            updated_author = repo.update_author(
                author,
                data.model_dump(exclude_unset=True)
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

        return updated_author

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while updating author",
            status_code=500
        )


async def delete_author_service(author_id: UUID) -> dict:
    """Delete author."""
    try:
        with AuthorRepository() as repo:
            author = repo.get_author_by_id(author_id)
            if not author:
                raise AppException("Author not found", status_code=404)

            # Check books reference
            with BookRepository() as book_repo:
                book_count = book_repo.count_by_author(author_id)

            if book_count > 0:
                raise AppException(
                    f"Author cannot be deleted: {book_count} book(s) reference this author.",
                    status_code=409,
                )

            repo.delete_author(author)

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
            "Something went wrong while deleting author",
            status_code=500
        )