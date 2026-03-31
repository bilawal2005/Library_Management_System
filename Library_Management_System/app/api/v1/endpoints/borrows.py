
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List

from app.dependencies.database import get_db
from app.services.borrow_service import (list_borrow_records_service,borrow_book_service,
                                         return_book_service,get_overdue_books_service)
from app.schemas.borrow_record import BorrowRecordCreate, BorrowRecordResponse
from app.constant import DEFAULT_LIMIT,DEFAULT_SKIP,MAX_LIMIT

router = APIRouter(prefix="/borrows", tags=["Borrow Records"])


@router.get("/", response_model=List[BorrowRecordResponse])
def list_borrow_records(db: Session = Depends(get_db),skip:int=Query(DEFAULT_SKIP,ge=0),
                        limit:int=Query(DEFAULT_LIMIT,ge=1,le=MAX_LIMIT)):
    return list_borrow_records_service(db,skip,limit)

@router.post("/", response_model=BorrowRecordResponse)
async def borrow_book(borrow: BorrowRecordCreate, db: Session = Depends(get_db)):
    return await borrow_book_service(db,borrow)


@router.put("/{id}/return", response_model=BorrowRecordResponse)
async def return_book(id: int, db: Session = Depends(get_db)):
    return await return_book_service(db,id)


@router.get("/overdue", response_model=List[BorrowRecordResponse])
def get_overdue_books(db: Session = Depends(get_db)):
    return get_overdue_books_service(db)