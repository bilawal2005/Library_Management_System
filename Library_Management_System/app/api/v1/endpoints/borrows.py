from uuid import UUID
from http import HTTPStatus
import logging

from fastapi import Depends

from app.constant import PaginationConfig
from app.exception import AppException
from app.schemas.response import Response
from app.schemas.borrow_record import BorrowRecordCreate
from app.services.borrow_service import (
    borrow_book_service,
    get_overdue_books_service,
    list_borrow_records_service,
    return_book_service,
)

logger = logging.getLogger(__name__)


def list_borrow_records(pagination: PaginationConfig = Depends()):
    try:
        result = list_borrow_records_service(pagination)

        logger.info("Successfully fetched borrow records")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while fetching borrow records: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while fetching borrow records: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch borrow records",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def borrow_book(borrow: BorrowRecordCreate):
    try:
        result = await borrow_book_service(borrow)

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
        logger.error(f"Unexpected error while borrowing book: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to borrow book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def return_book(borrow_id: UUID):
    try:
        result = await return_book_service(borrow_id)

        logger.info(f"Successfully returned book for borrow_id {borrow_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while returning book {borrow_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while returning book {borrow_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to return book",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


def get_overdue_books():
    try:
        result = get_overdue_books_service()

        logger.info("Successfully fetched overdue books")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while fetching overdue books: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while fetching overdue books: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch overdue books",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )