from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List, Optional

from app.models.book import Book
from app.repositories.book_repo import (get_book_by_id,get_book_by_isbn,get_books,
                                        create_book,update_book,delete_book,search_books)
from app.schemas.book import BookCreate, BookUpdate
from app.utils.logger import log_action
from app.services.notification_service import create_notification

def list_books_service(db: Session, author_id: Optional[int] = None, category_id: Optional[int] = None) -> List[Book]:
    return get_books(db,author_id,category_id)

def get_book_service(db: Session, book_id: int) -> Book:
    book = get_book_by_id(db,book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

async def create_book_service(db: Session, book: BookCreate) -> Book:
    existing = get_book_by_isbn(db,book.isbn)
    if existing:
        raise HTTPException(status_code=400, detail="ISBN already exists")
    new_book = create_book(db,book.model_dump())

    await log_action(
        action="CREATE",
        entity_type="BOOK",
        entity_id=new_book.id,
        member_id=new_book.author_id,
        details={"title": new_book.title}
    )
    await create_notification(
        member_id=new_book.author_id,
        type="NEW_BOOK",
        title="New Book Added",
        message=f"New book '{new_book.title}' is available",
        metadata={"book_id": new_book.id}
    )

    return new_book

async def update_book_service(db: Session, book_id: int, book_data: BookUpdate) -> Book:
    db_book = get_book_by_id(db,book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    updated_book=update_book(db,db_book,book_data.model_dump(exclude_unset=True))

    await log_action(
        action="UPDATE",
        entity_type="BOOK",
        entity_id=db_book.id,
        member_id=db_book.author_id,
        details={"updated_fields": list(book_data.model_dump(exclude_unset=True).keys())}
    )

    return update_book

async def delete_book_service(db: Session, book_id: int)->dict:
    db_book = get_book_by_id(db,book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    delete_book(db,db_book)

    await log_action(
        action="DELETE",
        entity_type="BOOK",
        entity_id=book_id,
        member_id=db_book.author_id,
        details={"message": "Book deleted"}
    )

    return {"detail": "Book deleted successfully"}

def search_books_service(db: Session,skip:int,limit:int,title: Optional[str] = None,
                         author: Optional[str] = None, isbn: Optional[str] = None,) -> List[Book]:
    return search_books(db,skip,limit,title,author,isbn)