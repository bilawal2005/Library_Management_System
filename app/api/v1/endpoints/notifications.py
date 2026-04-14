"""Notification API endpoints for managing user notifications."""

import logging
from http import HTTPStatus
from uuid import UUID

from beanie import PydanticObjectId
from fastapi import Depends

from app.constant import PaginationConfig
from app.exception import AppException
from app.repositories.notification_repo import NotificationRepository
from app.schemas.response import Response

logger = logging.getLogger(__name__)


async def get_member_notifications(
    member_id: UUID,
    pagination: PaginationConfig = Depends(),
    repo: NotificationRepository = Depends(),
):
    """Retrieve paginated notifications for a specific member."""
    try:
        result = await repo.get_member_notifications(
            member_id, pagination.skip, pagination.limit
        )

        logger.info(
            f"Successfully fetched notifications for member {member_id}"
        )

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while fetching notifications: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while fetching notifications: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to fetch notifications",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def mark_notification_as_read(
    notification_id: PydanticObjectId, repo: NotificationRepository = Depends()
):
    """Mark a specific notification as read."""
    try:
        result = await repo.mark_notification_as_read(notification_id)

        logger.info(f"Marked notification as read: {notification_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while marking notification read: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while marking notification read: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to update notification",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def mark_all_notifications_as_read(
    member_id: UUID, repo: NotificationRepository = Depends()
):
    """Mark all notifications as read for a specific member."""
    try:
        result = await repo.mark_all_notifications_as_read(member_id)

        logger.info(f"Marked all notifications as read for member {member_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while marking all notifications read: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while marking all notifications read: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to update notifications",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def delete_notification(
    notification_id: PydanticObjectId, repo: NotificationRepository = Depends()
):
    """Delete a specific notification."""
    try:
        await repo.delete_notification(notification_id)

        logger.info(f"Deleted notification {notification_id}")

        return Response.build_success_response(
            data={"message": "Notification deleted successfully"},
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while deleting notification: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while deleting notification: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to delete notification",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )
