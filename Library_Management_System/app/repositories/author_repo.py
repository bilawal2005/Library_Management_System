from typing import List

from pydantic import EmailStr
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.exception import AppException
from app.models.author import Author
from app.models.book import Book


def get_author_by_email(db: Session, email: EmailStr) -> Author:
    try:
        return db.query(Author).filter(Author.email == email).first()
    except SQLAlchemyError:
        raise AppException("Database error while fetching author by email", 500)


def create_author(db: Session, data: dict) -> Author:
    try:
        newAuthor = Author(**data)
        db.add(newAuthor)
        db.commit()
        db.refresh(newAuthor)
        return newAuthor
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while creating author", 500)


def get_authors(db: Session, skip: int, limit: int) -> List[Author]:
    try:
        return db.query(Author).offset(skip).limit(limit).all()
    except SQLAlchemyError:
        raise AppException("Database error while fetching author", 500)


def get_author_by_id(db: Session, author_id: int) -> Author:
    try:
        return db.query(Author).filter(Author.id == author_id).first()
    except SQLAlchemyError:
        raise AppException("Database error while fetching author by id", 500)


def update_author(db: Session, author: Author, update_data: dict) -> Author:
    try:
        for key, value in update_data.items():
            setattr(author, key, value)

        db.commit()
        db.refresh(author)
        return author
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while updating author", 500)


def delete_author(db: Session, author: Author):
    try:
        db.delete(author)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while deleting author", 500)


def count_books_by_author(db: Session, author_id: int) -> int:
    try:
        return db.query(Book).filter(Book.author_id == author_id).count()
    except SQLAlchemyError:
        raise AppException("Database error while counting books for author", 500)
