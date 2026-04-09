
from fastapi import Depends
from uuid import UUID


from app.schemas.book import BookCreate, BookUpdate,SearchBooksRequest,ListBooksRequest
from app.services.book_service import (
    create_book_service,
    delete_book_service,
    get_book_service,
    list_books_service,
    search_books_service,
    update_book_service,
)


def search_books(
    request:SearchBooksRequest=Depends()
):
    return search_books_service(request)


def list_books(
    request:ListBooksRequest=Depends()
):
    return list_books_service(request)


def get_book(book_id: UUID):
    return get_book_service(book_id)


async def create_book(book: BookCreate):
    return await create_book_service(book)


async def update_book(book_id: UUID, book: BookUpdate):
    return await update_book_service(book_id, book)


async def delete_book(book_id: UUID):
    return await delete_book_service(book_id)
