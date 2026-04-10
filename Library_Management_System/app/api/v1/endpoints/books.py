from http import HTTPStatus
from uuid import UUID

from fastapi import Depends

from app.schemas.book import (
    BookCreate,
    BookUpdate,
    ListBooksRequest,
    SearchBooksRequest,
)
from app.services.book_service import (
    create_book_service,
    delete_book_service,
    get_book_service,
    list_books_service,
    search_books_service,
    update_book_service,
)
from app.utils.response_handler import handle_response


@handle_response()
def search_books(request: SearchBooksRequest = Depends()):
    return search_books_service(request)


@handle_response()
def list_books(request: ListBooksRequest = Depends()):
    return list_books_service(request)


@handle_response()
def get_book(book_id: UUID):
    return get_book_service(book_id)


@handle_response(success_status=HTTPStatus.CREATED)
async def create_book(book: BookCreate):
    return await create_book_service(book)


@handle_response()
async def update_book(book_id: UUID, book: BookUpdate):
    return await update_book_service(book_id, book)


@handle_response()
async def delete_book(book_id: UUID):
    return await delete_book_service(book_id)
