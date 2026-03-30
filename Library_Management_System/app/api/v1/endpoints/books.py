
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.dependencies.database import get_db
from app.models.book import Book
from app.models.author import Author
from app.schemas.book import BookCreate, BookUpdate, BookResponse

router = APIRouter(prefix="/books", tags=["Books"])


@router.get("/",response_model=List[BookResponse])
def list_books(author_id: Optional[int] =None,category_id:Optional[int] = None,db: Session = Depends(get_db)):
    query = db.query(Book)
    if author_id:
        query = query.filter(Book.author_id == author_id)
    if category_id:
        query = query.filter(Book.category_id == category_id)
    books = query.all()
    return books


@router.get("/{id}", response_model=BookResponse)
def get_book(id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.post("/", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    existing = db.query(Book).filter(Book.isbn == book.isbn).first()
    if existing:
        raise HTTPException(status_code=400, detail="ISBN already exists")

    new_book = Book(**book.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


@router.put("/{id}", response_model=BookResponse)
def update_book(id: int, book: BookUpdate, db: Session = Depends(get_db)):
    db_book = db.query(Book).filter(Book.id == id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")

    for key, value in book.model_dump(exclude_unset=True).items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)
    return db_book


@router.delete("/{id}")
def delete_book(id: int, db: Session = Depends(get_db)):
    db_book = db.query(Book).filter(Book.id == id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(db_book)
    db.commit()
    return {"detail": "Book deleted successfully"}


@router.get("/search", response_model=List[BookResponse])
def search_books(title:Optional[str]=None,author:Optional[str]=None,
                 isbn:Optional[str]=None,
                 db:Session=Depends(get_db)):

    query = db.query(Book)

    if title:
        query = query.filter(Book.title == title)
    if author:
        query = query.filter(Book.author.has(Author.name == author))
    if isbn:
        query = query.filter(Book.isbn == isbn)

    book = query.first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    return book