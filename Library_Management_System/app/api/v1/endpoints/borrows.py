
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.dependencies.database import get_db
from app.models.borrow_record import BorrowRecord
from app.models.book import Book
from app.schemas.borrow_record import BorrowRecordCreate, BorrowRecordResponse
from app.models.member import Member

router = APIRouter(prefix="/borrows", tags=["Borrow Records"])


@router.get("/", response_model=List[BorrowRecordResponse])
def list_borrow_records(db: Session = Depends(get_db)):
    borrow_records = db.query(BorrowRecord).all()
    return borrow_records

@router.post("/", response_model=BorrowRecordResponse)
def borrow_book(borrow: BorrowRecordCreate, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == borrow.book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    if book.copies_available <= 0:
        raise HTTPException(status_code=400, detail="No copies available for this book")

    member = db.query(Member).filter(Member.id == borrow.member_id).first()
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    new_borrow = BorrowRecord(**borrow.model_dump())
    db.add(new_borrow)
    db.commit()
    db.refresh(new_borrow)

    book.copies_available -= 1
    db.commit()
    db.refresh(book)

    return new_borrow


@router.put("/{id}/return", response_model=BorrowRecordResponse)
def return_book(id: int, db: Session = Depends(get_db)):
    borrow_record = db.query(BorrowRecord).filter(BorrowRecord.id == id).first()
    if not borrow_record:
        raise HTTPException(status_code=404, detail="Borrow record not found")

    if borrow_record.status == "returned":
        raise HTTPException(status_code=400, detail="Book already returned")

    borrow_record.status = "returned"
    borrow_record.return_date = datetime.now()
    db.commit()
    db.refresh(borrow_record)

    book = db.query(Book).filter(Book.id == borrow_record.book_id).first()
    book.copies_available += 1
    db.commit()
    db.refresh(book)

    return borrow_record


@router.get("/overdue", response_model=List[BorrowRecordResponse])
def get_overdue_books(db: Session = Depends(get_db)):
    now = datetime.now()
    overdue_books = db.query(BorrowRecord).filter(BorrowRecord.due_date<now,
                                                  BorrowRecord.status !="returned").all()
    return overdue_books