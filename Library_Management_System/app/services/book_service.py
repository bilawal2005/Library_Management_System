from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List, Optional

from app.models.book import Book
from app.models.author import Author
from app.schemas.book import BookCreate, BookUpdate
from app.utils.logger import log_action
from app.services.notification_service import create_notification

def list_books_service(db: Session, author_id: Optional[int] = None, category_id: Optional[int] = None) -> List[Book]:
    query = db.query(Book)
    if author_id is not None:
        query = query.filter(Book.author_id == author_id)
    if category_id is not None:
        query = query.filter(Book.category_id == category_id)
    return query.all()

def get_book_service(db: Session, book_id: int) -> Book:
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

async def create_book_service(db: Session, book: BookCreate) -> Book:
    existing = db.query(Book).filter(Book.isbn == book.isbn).first()
    if existing:
        raise HTTPException(status_code=400, detail="ISBN already exists")
    new_book = Book(**book.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)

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
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    for key, value in book_data.model_dump(exclude_unset=True).items():
        setattr(db_book, key, value)

    await log_action(
        action="UPDATE",
        entity_type="BOOK",
        entity_id=db_book.id,
        member_id=db_book.author_id,
        details={"updated_fields": list(book_data.model_dump(exclude_unset=True).keys())}
    )
    db.commit()
    db.refresh(db_book)

    return db_book

async def delete_book_service(db: Session, book_id: int)->dict:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")

    await log_action(
        action="DELETE",
        entity_type="BOOK",
        entity_id=book_id,
        member_id=db_book.author_id,
        details={"message": "Book deleted"}
    )
    db.delete(db_book)
    db.commit()

    return {"detail": "Book deleted successfully"}

def search_books_service(db: Session,skip:int,limit:int,title: Optional[str] = None,
                         author: Optional[str] = None, isbn: Optional[str] = None,) -> List[Book]:
    query = db.query(Book)
    if title:
        query = query.filter(Book.title == title)
    if author:
        query = query.join(Author).filter(Author.name == author)
    if isbn:
        query = query.filter(Book.isbn == isbn)
    book = query.offset(skip).limit(limit).all()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book