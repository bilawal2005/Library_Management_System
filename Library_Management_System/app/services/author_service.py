
from sqlalchemy.orm import Session
from fastapi import Query
from typing import List

from app.repositories.author_repo import(get_author_by_email,create_author,get_authors,
                                         get_author_by_id,update_author,delete_author,
                                         count_books_by_author)
from app.models.author import Author
from app.schemas.author import AuthorCreate, AuthorUpdate
from app.utils.logger import log_action
from app.services.notification_service import create_notification
from app.constant import DEFAULT_LIMIT,DEFAULT_SKIP,MAX_LIMIT
from app.exception import AppException

async def create_author_helper(db: Session, author: AuthorCreate) -> Author:
    existing = get_author_by_email(db,author.email)
    if existing:
        raise AppException("Email already exists",status_code=409)
    new_author = create_author(db,author.model_dump())

    await log_action(
        action="CREATE",
        entity_type="AUTHOR",
        entity_id=new_author.id,
        member_id=new_author.id,
        details={"name": new_author.name}
    )

    return new_author

def get_authors_helper(db: Session,skip:int =Query(DEFAULT_SKIP,ge=0),limit:int=Query(DEFAULT_LIMIT,ge=1,le=MAX_LIMIT))->List:
    return get_authors(db,skip,limit)

def get_author_helper(db: Session, author_id: int):
    author = get_author_by_id(db,author_id)
    if not author:
        raise AppException("Author not found",status_code=404)
    return author

async def update_author_helper(db: Session, author_id: int, data: AuthorUpdate)->Author:
    author = get_author_by_id(db,author_id)
    if not author:
        raise AppException("Author not found",status_code=404)
    updated_author=update_author(db,author,data.model_dump(exclude_unset=True))

    await log_action(
        action="UPDATE",
        entity_type="AUTHOR",
        entity_id=author.id,
        details={"updated_fields": list(data.model_dump(exclude_unset=True).keys())}
    )

    return updated_author

async def delete_author_helper(db: Session, author_id: int)->dict:
    author = get_author_by_id(db,author_id)
    if not author:
        raise AppException("Author not found",status_code=404)
    
    book_count = count_books_by_author(db,author_id)
    if book_count > 0:
        raise AppException(
            f"Author cannot be deleted: {book_count} book(s) reference this author.",
            status_code=409
        )
    
    await create_notification(
        member_id=author.id,
        notification_type="AUTHOR",
        title="Author Deleted",
        message=f"Author '{author.name}' is deleted",
        metadata={"Author_id": author.id},
        owner="talha don"
    )
    delete_author(db,author)
    return {"message": "Author deleted successfully"}