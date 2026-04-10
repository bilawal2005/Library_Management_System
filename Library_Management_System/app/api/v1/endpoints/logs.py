from http import HTTPStatus
import logging

from fastapi import Depends

from app.exception import AppException
from app.schemas.response import Response
from app.schemas.activitylog import (
    ActivityLogRequest,
    BookActivityLogRequest,
    MemberActivityLogRequest,
)
from app.services.activitylog_service import (
    get_activity_logs_service,
    get_book_activity_logs_service,
    get_member_activity_logs_service,
)

logger = logging.getLogger(__name__)


async def get_activity_logs(
    request: ActivityLogRequest = Depends(),
):
    try:
        result = await get_activity_logs_service(request)

        logger.info("Successfully fetched activity logs")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while fetching activity logs: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while fetching activity logs: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch activity logs",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def get_member_activity_logs(
    request: MemberActivityLogRequest = Depends(),
):
    try:
        result = await get_member_activity_logs_service(request)

        logger.info("Successfully fetched member activity logs")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while fetching member activity logs: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while fetching member activity logs: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch member activity logs",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def get_book_activity_logs(
    request: BookActivityLogRequest = Depends(),
):
    try:
        result = await get_book_activity_logs_service(request)

        logger.info("Successfully fetched book activity logs")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while fetching book activity logs: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while fetching book activity logs: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch book activity logs",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )