from typing import List, Optional
from uuid import UUID
from fastapi import Depends
from pydantic import EmailStr
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.models.author import Author


class AuthorRepository:
    def __init__(self,db:Session=Depends(get_db)):
        self.db=db

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        try:
            next(self._gen)
        except StopIteration:
            pass

    def get_author_by_email(self, email: EmailStr) -> Optional[Author]:
        return self.db.query(Author).filter(Author.email == email).first()

    def create_author(self, data: dict) -> Author:
        author = Author(**data)
        self.db.add(author)
        self.db.flush()
        return author

    def get_authors(self, skip: int, limit: int) -> List[Author]:
        return self.db.query(Author).offset(skip).limit(limit).all()

    def get_author_by_id(self, author_id: UUID) -> Optional[Author]:
        return self.db.query(Author).filter(Author.id == author_id).first()

    def update_author(self, author: Author, data: dict) -> Author:
        for key, value in data.items():
            setattr(author, key, value)
        self.db.flush()
        return author

    def delete_author(self, author: Author):
        self.db.delete(author)
        self.db.flush()
