
from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime,timezone
from typing import List

from .notification_service import create_notification
from app.models.borrow_record import BorrowRecord
from app.models.book import Book
from app.models.member import Member
from app.schemas.borrow_record import BorrowRecordCreate
from app.utils.logger import log_action

def list_borrow_records_service(db: Session,skip:int,limit:int) -> List[BorrowRecord]:
    return db.query(BorrowRecord).offset(skip).limit(limit).all()

async def borrow_book_service(db: Session, borrow: BorrowRecordCreate) -> BorrowRecord:
    book = db.query(Book).filter(Book.id == borrow.book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    if book.copies_available <= 0:
        raise HTTPException(status_code=400, detail="No copies available for this book")

    member = db.query(Member).filter(Member.id == borrow.member_id,Member.is_active==True).first()
    if not member:
        raise HTTPException(status_code=404, detail="Active Member not found")

    new_borrow = BorrowRecord(**borrow.model_dump())

    await log_action(
        action="BORROW",
        entity_type="BOOK",
        entity_id=book.id,
        member_id=member.id,
        details={"borrow_id": new_borrow.id}
    )

    await create_notification(
        member_id=member.id,
        type="BORROW",
        title="Book Borrowed",
        message=f"You borrowed '{book.title}'",
        metadata={"book_id": book.id}
    )
    db.add(new_borrow)
    book.copies_available -= 1
    db.flush()

    db.refresh(new_borrow)

    db.refresh(book)
    db.commit()

    return new_borrow

async def return_book_service(db: Session, borrow_id: int) -> BorrowRecord:
    borrow_record = db.query(BorrowRecord).filter(BorrowRecord.id == borrow_id).first()
    if not borrow_record:
        raise HTTPException(status_code=404, detail="Borrow record not found")

    if borrow_record.status == "returned":
        raise HTTPException(status_code=400, detail="Book already returned")

    book = db.query(Book).filter(Book.id == borrow_record.book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    borrow_record.status = "returned"
    borrow_record.return_date = datetime.now(timezone.utc)
    book.copies_available += 1
    db.flush()
    db.refresh(borrow_record)
    db.refresh(book)

    db.commit()

    await log_action(
        action="RETURN",
        entity_type="BOOK",
        entity_id=book.id,
        member_id=borrow_record.member_id,
        details={"borrow_id": borrow_record.id}
    )
    await create_notification(
        member_id=borrow_record.member_id,
        type="RETURN",
        title="Book Returned",
        message=f"You returned '{book.title}'",
        metadata={"book_id": book.id}
    )



    return borrow_record

def get_overdue_books_service(db: Session) -> List[BorrowRecord]:
    now = datetime.now()
    overdue_books = db.query(BorrowRecord).filter(
        BorrowRecord.due_date < now,
        BorrowRecord.status != "returned"
    ).all()

    for borrow in overdue_books:
        if borrow.status != "overdue":
            borrow.status = "overdue"
    db.commit() 
    return overdue_books