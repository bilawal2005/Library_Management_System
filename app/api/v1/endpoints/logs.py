"""Activity log API endpoints for retrieving system activity logs."""

import logging
from http import HTTPStatus

from fastapi import Depends

from app.exception import AppException
from app.repositories.activitylog_repo import ActivityLogRepository
from app.schemas.activitylog import (
    ActivityLogRequest,
    BookActivityLogRequest,
    MemberActivityLogRequest,
)
from app.schemas.response import Response

logger = logging.getLogger(__name__)


async def get_activity_logs(
    request: ActivityLogRequest = Depends(),
    repo: ActivityLogRepository = Depends(),
):
    """Retrieve general activity logs with optional filtering."""
    try:
        result = await repo.get_activity_logs(request)

        logger.info("Successfully fetched activity logs")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while fetching activity logs: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while fetching activity logs: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to fetch activity logs",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def get_member_activity_logs(
    request: MemberActivityLogRequest = Depends(),
    repo: ActivityLogRepository = Depends(),
):
    """Retrieve activity logs specific to a member."""
    try:
        result = await repo.get_member_activity_logs(request)

        logger.info("Successfully fetched member activity logs")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while fetching member activity logs: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while fetching member activity logs: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to fetch member activity logs",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def get_book_activity_logs(
    request: BookActivityLogRequest = Depends(),
    repo: ActivityLogRepository = Depends(),
):
    """Retrieve activity logs specific to a book."""
    try:
        result = await repo.get_book_activity_logs(request)

        logger.info("Successfully fetched book activity logs")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while fetching book activity logs: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while fetching book activity logs: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to fetch book activity logs",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )
