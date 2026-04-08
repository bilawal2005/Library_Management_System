from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.author import Author
from app.models.book import Book


def get_book_by_id(db: Session, book_id: int) -> Optional[Book]:
    return db.query(Book).filter(Book.id == book_id).first()


def count_books_by_author(db: Session, author_id: int) -> int:
    return db.query(Book).filter(Book.author_id == author_id).count()


def get_book_by_isbn(db: Session, isbn: str) -> Optional[Book]:
    return db.query(Book).filter(Book.isbn == isbn).first()


def get_books(
    skip: int,
    limit: int,
    db: Session,
    author_id: Optional[int],
    category_id: Optional[int],
) -> List[Book]:
    query = db.query(Book)

    if author_id is not None:
        query = query.filter(Book.author_id == author_id)

    if category_id is not None:
        query = query.filter(Book.category_id == category_id)

    return query.offset(skip).limit(limit).all()


def create_book(db: Session, data: dict) -> Book:
    book = Book(**data)
    db.add(book)
    db.flush()
    return book


def update_book(db: Session, book: Book, data: dict) -> Book:
    for key, value in data.items():
        setattr(book, key, value)
    db.flush()
    return book


def delete_book(db: Session, book: Book):
    db.delete(book)
    db.flush()


def search_books(
    db: Session,
    skip: int,
    limit: int,
    title: Optional[str],
    author: Optional[str],
    isbn: Optional[str],
) -> List[Book]:

    query = db.query(Book)

    if title:
        query = query.filter(Book.title.ilike(f"%{title}%"))
    if author:
        query = query.join(Author).filter(Author.name.ilike(f"%{author}%"))
    if isbn:
        query = query.filter(Book.isbn == isbn)

    return query.offset(skip).limit(limit).all()
