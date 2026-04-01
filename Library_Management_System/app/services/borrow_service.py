
from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime,timezone
from typing import List

from .notification_service import create_notification
from app.models.borrow_record import BorrowRecord
from app.schemas.borrow_record import BorrowRecordCreate
from app.utils.logger import log_action
from app.repositories.borrow_repo import (get_borrow_records,get_overdue_books,
                                          get_book_for_update,get_active_member,
                                          create_borrow,get_borrow_by_id,return_borrow)

def list_borrow_records_service(db: Session,skip:int,limit:int) -> List[BorrowRecord]:
    return get_borrow_records(db,skip,limit)

async def borrow_book_service(db: Session, borrow: BorrowRecordCreate) -> BorrowRecord:
    book = get_book_for_update(db,borrow.book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    if book.copies_available <= 0:
        raise HTTPException(status_code=400, detail="No copies available for this book")

    member = get_active_member(db,borrow.member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Active Member not found")

    new_borrow = create_borrow(db,book,borrow.model_dump())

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

    return new_borrow

async def return_book_service(db: Session, borrow_id: int) -> BorrowRecord:
    borrow_record = get_borrow_by_id(db,borrow_id)
    if not borrow_record:
        raise HTTPException(status_code=404, detail="Borrow record not found")

    if borrow_record.status == "returned":
        raise HTTPException(status_code=400, detail="Book already returned")

    book = get_book_for_update(db,borrow_record.book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    updated_borrow=return_borrow(db,borrow_record,book)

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



    return updated_borrow

def get_overdue_books_service(db: Session) -> List[BorrowRecord]:
    now = datetime.now(timezone.utc)
    return get_overdue_books(db,now)