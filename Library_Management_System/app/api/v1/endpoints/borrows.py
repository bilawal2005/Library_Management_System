from http import HTTPStatus
from uuid import UUID

from fastapi import Depends

from app.constant import PaginationConfig
from app.schemas.borrow_record import BorrowRecordCreate
from app.services.borrow_service import (
    borrow_book_service,
    get_overdue_books_service,
    list_borrow_records_service,
    return_book_service,
)
from app.utils.response_handler import handle_response


@handle_response()
def list_borrow_records(pagination: PaginationConfig = Depends()):
    return list_borrow_records_service(pagination)


@handle_response(success_status=HTTPStatus.CREATED)
async def borrow_book(borrow: BorrowRecordCreate):
    return await borrow_book_service(borrow)


@handle_response()
async def return_book(borrow_id: UUID):
    return await return_book_service(borrow_id)


@handle_response()
def get_overdue_books():
    return get_overdue_books_service()
