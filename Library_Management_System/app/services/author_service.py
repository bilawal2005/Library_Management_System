from typing import List

from fastapi import Query
from sqlalchemy.orm import Session

from app.constant import DEFAULT_LIMIT, DEFAULT_SKIP, MAX_LIMIT
from app.exception import AppException
from app.models.author import Author
from app.repositories.author_repo import (
    count_books_by_author,
    create_author,
    delete_author,
    get_author_by_email,
    get_author_by_id,
    get_authors,
    update_author,
)
from app.schemas.author import AuthorCreate, AuthorUpdate
from app.services.notification_service import create_notification
from app.utils.logger import log_action


async def create_author_helper(db: Session, author: AuthorCreate) -> Author:
    try:
        existing = get_author_by_email(db, author.email)
        if existing:
            raise AppException("Email already exists", status_code=409)
        new_author = create_author(db, author.model_dump())
        try:
            await log_action(
                action="CREATE",
                entity_type="AUTHOR",
                entity_id=new_author.id,
                member_id=new_author.id,
                details={"name": new_author.name},
            )
        except Exception as e:
            raise AppException(f"Logging failed: {str(e)}", 500)

        return new_author
    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while creating author", 500)


def get_authors_helper(
    db: Session,
    skip: int = Query(DEFAULT_SKIP, ge=0),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT),
) -> List:
    try:
        return get_authors(db, skip, limit)
    except Exception:
        raise AppException("Something went wrong while fetching author", 500)


def get_author_helper(db: Session, author_id: int):
    try:
        author = get_author_by_id(db, author_id)
        if not author:
            raise AppException("Author not found", status_code=404)
        return author
    except Exception:
        raise AppException("Something went wrong while fetching author", 500)


async def update_author_helper(
    db: Session, author_id: int, data: AuthorUpdate
) -> Author:
    try:
        author = get_author_by_id(db, author_id)
        if not author:
            raise AppException("Author not found", status_code=404)
        updated_author = update_author(db, author, data.model_dump(exclude_unset=True))
        try:
            await log_action(
                action="UPDATE",
                entity_type="AUTHOR",
                entity_id=author.id,
                details={
                    "updated_fields": list(data.model_dump(exclude_unset=True).keys())
                },
            )
        except Exception as e:
            raise AppException(f"Logging failed: {str(e)}", 500)
        return updated_author
    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while updating author", 500)


async def delete_author_helper(db: Session, author_id: int) -> dict:
    try:
        author = get_author_by_id(db, author_id)
        if not author:
            raise AppException("Author not found", status_code=404)

        book_count = count_books_by_author(db, author_id)
        if book_count > 0:
            raise AppException(
                f"Author cannot be deleted: {book_count} book(s) reference this author.",
                status_code=409,
            )
        try:
            await create_notification(
                member_id=author.id,
                notification_type="AUTHOR",
                title="Author Deleted",
                message=f"Author '{author.name}' is deleted",
                metadata={"Author_id": author.id},
                owner="talha don",
            )
        except Exception as e:
            raise AppException(f"notification failed: {str(e)}", 500)
        delete_author(db, author)
        return {"message": "Author deleted successfully"}
    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while deleting author", 500)
