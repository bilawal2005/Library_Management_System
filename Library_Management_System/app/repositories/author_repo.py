from typing import List

from pydantic import EmailStr
from sqlalchemy.orm import Session

from app.models.author import Author
from app.repositories.book_repo import count_books_by_author


def get_author_by_email(db: Session, email: EmailStr) -> Author:
    return db.query(Author).filter(Author.email == email).first()


def create_author(db: Session, data: dict) -> Author:
    new_author = Author(**data)
    db.add(new_author)
    db.flush()
    return new_author
    


def get_authors(db: Session, skip: int, limit: int) -> List[Author]:
    return db.query(Author).offset(skip).limit(limit).all()


def get_author_by_id(db: Session, author_id: int) -> Author:
    return db.query(Author).filter(Author.id == author_id).first()


def update_author(db: Session, author: Author, update_data: dict) -> Author:
    for key, value in update_data.items():
        setattr(author, key, value)

    db.flush()
    return author


def delete_author(db: Session, author: Author):
    db.delete(author)
    db.flush()

