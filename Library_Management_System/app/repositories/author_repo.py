
from sqlalchemy.orm import Session
from typing import List
from pydantic import EmailStr

from app.models.author import Author
from app.models.book import Book


def get_author_by_email(db:Session,email:EmailStr)->Author:
    return db.query(Author).filter(Author.email==email).first()

def create_author(db:Session,data:dict)->Author:
    newAuthor=Author(**data)
    db.add(newAuthor)
    db.commit()
    db.refresh(newAuthor)
    return newAuthor

def get_authors(db: Session,skip: int,limit: int)->List[Author]:
    return db.query(Author).offset(skip).limit(limit).all()

def get_author_by_id(db: Session, author_id: int) -> Author:
    return db.query(Author).filter(Author.id == author_id).first()

def update_author(db: Session, author: Author, update_data: dict) -> Author:
    for key, value in update_data.items():
        setattr(author, key, value)

    db.commit()
    db.refresh(author)
    return author

def delete_author(db: Session, author: Author):
    db.delete(author)
    db.commit()

def count_books_by_author(db: Session, author_id: int) -> int:
    return db.query(Book).filter(Book.author_id == author_id).count()

