from typing import List, Optional

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.exception import AppException
from app.models.author import Author
from app.models.book import Book


def get_book_by_id(db: Session, book_id: int) -> Optional[Book]:
    try:
        return db.query(Book).filter(Book.id == book_id).first()
    except SQLAlchemyError:
        raise AppException("Database error while fetching book by id", 500)


def get_book_by_isbn(db: Session, isbn: str) -> Optional[Book]:
    try:
        return db.query(Book).filter(Book.isbn == isbn).first()
    except SQLAlchemyError:
        raise AppException("Database error while fetching book by ISBN", 500)


def get_books(
    skip: int,
    limit: int,
    db: Session,
    author_id: Optional[int],
    category_id: Optional[int],
) -> List[Book]:
    try:
        query = db.query(Book)

        if author_id is not None:
            query = query.filter(Book.author_id == author_id)

        if category_id is not None:
            query = query.filter(Book.category_id == category_id)

        return query.offset(skip).limit(limit).all()
    except SQLAlchemyError:
        raise AppException("Database error while fetching books", 500)


def create_book(db: Session, data: dict) -> Book:
    try:
        book = Book(**data)
        db.add(book)
        db.commit()
        db.refresh(book)
        return book
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while creating book", 500)


def update_book(db: Session, book: Book, data: dict) -> Book:
    try:
        for key, value in data.items():
            setattr(book, key, value)

        db.commit()
        db.refresh(book)
        return book
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while updating book", 500)


def delete_book(db: Session, book: Book):
    try:
        db.delete(book)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while deleting book", 500)


def search_books(
    db: Session,
    skip: int,
    limit: int,
    title: Optional[str],
    author: Optional[str],
    isbn: Optional[str],
) -> List[Book]:

    try:
        query = db.query(Book)

        if title:
            query = query.filter(Book.title == title)
        if author:
            query = query.join(Author).filter(Author.name == author)
        if isbn:
            query = query.filter(Book.isbn == isbn)

        return query.offset(skip).limit(limit).all()
    except SQLAlchemyError:
        raise AppException("Database error while searching books", 500)
