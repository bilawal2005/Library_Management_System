from typing import List, Optional
from uuid import UUID

from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.models.author import Author
from app.models.book import Book


class BookRepository:
    def __init__(self):
        self._gen = get_db()
        self.db: Session = next(self._gen)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        try:
            next(self._gen)
        except StopIteration:
            pass

    def get_by_id(self, book_id: UUID) -> Optional[Book]:
        return self.db.query(Book).filter(Book.id == book_id).first()

    def get_by_isbn(self, isbn: str) -> Optional[Book]:
        return self.db.query(Book).filter(Book.isbn == isbn).first()

    def get_all(
        self,
        skip: int = 0,
        limit: int = 10,
        author_id: Optional[UUID] = None,
        category_id: Optional[UUID] = None,
    ) -> List[Book]:
        query = self.db.query(Book)
        if author_id:
            query = query.filter(Book.author_id == author_id)
        if category_id:
            query = query.filter(Book.category_id == category_id)
        return query.offset(skip).limit(limit).all()

    def create(self, data: dict) -> Book:
        book = Book(**data)
        self.db.add(book)
        self.db.flush()
        return book

    def update(self, book: Book, data: dict) -> Book:
        for key, value in data.items():
            setattr(book, key, value)
        self.db.flush()
        return book

    def delete(self, book: Book):
        self.db.delete(book)
        self.db.flush()

    def count_by_author(self, author_id: UUID) -> int:
        return self.db.query(Book).filter(Book.author_id == author_id).count()

    def search(
        self,
        skip: int = 0,
        limit: int = 10,
        title: Optional[str] = None,
        author: Optional[str] = None,
        isbn: Optional[str] = None,
    ) -> List[Book]:
        query = self.db.query(Book)
        if title:
            query = query.filter(Book.title.ilike(f"%{title}%"))
        if author:
            query = query.join(Author).filter(Author.name.ilike(f"%{author}%"))
        if isbn:
            query = query.filter(Book.isbn == isbn)
        return query.offset(skip).limit(limit).all()
