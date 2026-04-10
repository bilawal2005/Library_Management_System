from uuid import UUID
from http import HTTPStatus
import logging

from fastapi import Depends

from app.exception import AppException
from app.schemas.response import Response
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

logger = logging.getLogger(__name__)


def search_books(request: SearchBooksRequest = Depends()):
    try:
        result = search_books_service(request)

        logger.info("Successfully searched books")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while searching books: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while searching books: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to search books",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


def list_books(request: ListBooksRequest = Depends()):
    try:
        result = list_books_service(request)

        logger.info("Successfully fetched books list")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while listing books: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while listing books: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch books",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


def get_book(book_id: UUID):
    try:
        result = get_book_service(book_id)

        logger.info(f"Successfully fetched book {book_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error for book {book_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error for book {book_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def create_book(book: BookCreate):
    try:
        result = await create_book_service(book)

        logger.info("Successfully created book")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.CREATED,
        )

    except AppException as e:
        logger.error(f"App error while creating book: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while creating book: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to create book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def update_book(book_id: UUID, book: BookUpdate):
    try:
        result = await update_book_service(book_id, book)

        logger.info(f"Successfully updated book {book_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while updating book {book_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while updating book {book_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to update book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def delete_book(book_id: UUID):
    try:
        result = await delete_book_service(book_id)

        logger.info(f"Successfully deleted book {book_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while deleting book {book_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while deleting book {book_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to delete book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )