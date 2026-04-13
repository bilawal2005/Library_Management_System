"""Borrow API endpoints for managing book borrowing operations."""

import logging
from http import HTTPStatus
from uuid import UUID

from fastapi import Depends

from app.constant import PaginationConfig
from app.exception import AppException
from app.repositories.borrow_repo import BorrowRepository
from app.schemas.borrow_record import BorrowRecordCreate
from app.schemas.response import Response

logger = logging.getLogger(__name__)


def list_borrow_records(
    pagination: PaginationConfig = Depends(),
    repo: BorrowRepository = Depends(),
):
    """Retrieve a paginated list of borrow records."""
    try:
        result = repo.list_borrow_records(pagination)

        logger.info("Successfully fetched borrow records")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while fetching borrow records: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while fetching borrow records: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to fetch borrow records",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def borrow_book(
    borrow: BorrowRecordCreate, repo: BorrowRepository = Depends()
):
    """Create a new book borrowing record."""
    try:
        result = await repo.borrow_book(borrow)

        logger.info("Successfully borrowed book")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.CREATED,
        )

    except AppException as e:
        logger.error(f"App error while borrowing book: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while borrowing book: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to borrow book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def return_book(borrow_id: UUID, repo: BorrowRepository = Depends()):
    """Return a borrowed book by borrow record ID."""
    try:
        result = await repo.return_book(borrow_id)

        logger.info(f"Successfully returned book for borrow_id {borrow_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while returning book {borrow_id}: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while returning book {borrow_id}: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to return book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


def get_overdue_books(repo: BorrowRepository = Depends()):
    """Retrieve a list of overdue borrowed books."""
    try:
        result = repo.get_overdue_books()

        logger.info("Successfully fetched overdue books")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while fetching overdue books: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while fetching overdue books: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to fetch overdue books",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )
