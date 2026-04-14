"""Book API endpoints for managing library books."""

import logging
from http import HTTPStatus
from uuid import UUID

from fastapi import Depends

from app.exception import AppException
from app.repositories.book_repo import BookRepository
from app.schemas.book import (
    BookCreate,
    BookUpdate,
    ListBooksRequest,
    SearchBooksRequest,
)
from app.schemas.response import Response

logger = logging.getLogger(__name__)


def search_books(
    request: SearchBooksRequest = Depends(), repo: BookRepository = Depends()
):
    """Search for books based on various criteria."""
    try:
        result = repo.search_books(request)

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
        logger.error(
            f"Unexpected error while searching books: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to search books",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


def list_books(
    request: ListBooksRequest = Depends(), repo: BookRepository = Depends()
):
    """Retrieve a paginated list of books with optional filtering."""
    try:
        result = repo.list_books(request)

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
        logger.error(
            f"Unexpected error while listing books: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to fetch books",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


def get_book(book_id: UUID, repo: BookRepository = Depends()):
    """Retrieve a specific book by ID."""
    try:
        result = repo.get_book(book_id)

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
        logger.error(
            f"Unexpected error for book {book_id}: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to fetch book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def create_book(book: BookCreate, repo: BookRepository = Depends()):
    """Create a new book record."""
    try:
        result = await repo.create_book(book)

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
        logger.error(
            f"Unexpected error while creating book: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to create book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def update_book(
    book_id: UUID, book: BookUpdate, repo: BookRepository = Depends()
):
    """Update an existing book record."""
    try:
        result = await repo.update_book_by_id(book_id, book)

        logger.info(f"Successfully updated book {book_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while updating book {book_id}: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while updating book {book_id}: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to update book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def delete_book(book_id: UUID, repo: BookRepository = Depends()):
    """Delete a book record by ID."""
    try:
        result = await repo.delete_book_by_id(book_id)

        logger.info(f"Successfully deleted book {book_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while deleting book {book_id}: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while deleting book {book_id}: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to delete book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )
